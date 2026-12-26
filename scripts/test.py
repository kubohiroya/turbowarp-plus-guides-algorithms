"""Validate emitted SB3 block topology and evaluate the used opcode subset.

This is a deterministic structural/semantic check, not a claim of running the
browser Editor or an implementation of the Scratch VM.
"""
import json,operator,math,unittest
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]

class Runner:
    def __init__(self,ident):
        with ZipFile(ROOT/'docs/talk-lessons'/f'{ident}.sb3') as z:self.raw=json.loads(z.read('project.json'))
        self.t=next(t for t in self.raw['targets'] if not t['isStage'])
        self.blocks=self.t['blocks']
        self.vars={k:v[1] for k,v in self.t['variables'].items()}
        self.lists={k:v[1][:] for k,v in self.t['lists'].items()}
        self.steps=0;self.args=[];self.data={};self.count={'read':0,'write':0,'swap':0}
        for k,b in self.blocks.items():
            if b['next']:assert self.blocks[b['next']]['parent']==k,(ident,k,b['next'])
            for inp in b['inputs'].values():
                if isinstance(inp[1],str):assert self.blocks[inp[1]]['parent']==k,(ident,k,inp)
            assert b['topLevel']==(b['parent'] is None)
    def literal(self,i):
        if i[0]==12:return self.vars[i[2]]
        if i[0] in (4,5,6,7,8):return float(i[1]) if '.' in i[1] else int(i[1])
        return i[1]
    def evaluate(self,key):
        b=self.blocks[key];op=b['opcode'];a=lambda i:self.input(b,i)
        if op=='argument_reporter_string_number':return self.args[-1]
        if op=='operator_mathop':return math.floor(a('NUM'))
        if op=='operator_join':return str(a('STRING1'))+str(a('STRING2'))
        if op.startswith('operator_'):
            name=op[9:]
            if name=='not':return not a('OPERAND')
            if name in {'add','subtract','multiply','divide','mod'}:return dict(add=operator.add,subtract=operator.sub,multiply=operator.mul,divide=operator.truediv,mod=operator.mod)[name](a('NUM1'),a('NUM2'))
            if name=='or':return a('OPERAND1') or a('OPERAND2')
            if name=='and':return a('OPERAND1') and a('OPERAND2')
            return dict(equals=operator.eq,gt=operator.gt,lt=operator.lt)[name](a('OPERAND1'),a('OPERAND2'))
        if op.startswith('data_'):
            l=self.lists[b['fields']['LIST'][1]]
            if op=='data_lengthoflist':return len(l)
            if op=='data_listcontainsitem':return a('ITEM') in l
            if op=='data_itemoflist':return l[int(a('INDEX'))-1]
        if op.endswith('_getTextAtPath'):
            self.count['read']+=1;idx=int(a('PATH')[2:-1]);return self.data[a('NAME')][idx]
        if op.endswith('_toJson'):
            self.count['read']+=1;return json.dumps(self.data[a('NAME')],separators=(',',':'))
        raise AssertionError(op)
    def input(self,b,name):
        ref=b['inputs'][name][1]
        return self.evaluate(ref) if isinstance(ref,str) else self.literal(ref)
    def run(self,key):
        while key:
            self.steps+=1;assert self.steps<30000,'run did not stop'
            b=self.blocks[key];op=b['opcode'];a=lambda i:self.input(b,i)
            stack=lambda i:self.run(b['inputs'][i][1])
            if op=='data_setvariableto':self.vars[b['fields']['VARIABLE'][1]]=a('VALUE')
            elif op in ('control_if','control_if_else'):
                if a('CONDITION'):stack('SUBSTACK')
                elif op=='control_if_else':stack('SUBSTACK2')
            elif op=='control_repeat':
                for _ in range(int(a('TIMES'))):stack('SUBSTACK')
            elif op=='control_repeat_until':
                while not a('CONDITION'):stack('SUBSTACK')
            elif op=='procedures_call':
                self.args.append(a('p_n'));self.run(next(b['next'] for b in self.blocks.values() if b['opcode']=='procedures_definition'));self.args.pop()
            elif op=='data_deletealloflist':self.lists[b['fields']['LIST'][1]].clear()
            elif op in ('data_addtolist','data_insertatlist','data_deleteoflist','data_replaceitemoflist'):
                l=self.lists[b['fields']['LIST'][1]]
                if op=='data_addtolist':l.append(a('ITEM'))
                else:
                    i=int(a('INDEX'))-1
                    if op=='data_insertatlist':l.insert(i,a('ITEM'))
                    elif op=='data_deleteoflist':del l[i]
                    else:l[i]=a('ITEM')
            elif op.endswith('_parseJson'):self.data[a('NAME')]=json.loads(a('TEXT'));self.count['write']+=1
            elif op.endswith('_swapItems'):
                l=self.data[a('NAME')];i,j=int(a('A')),int(a('B'));l[i],l[j]=l[j],l[i];self.count['swap']+=1
            else:assert op=='event_whenflagclicked',op
            key=b['next']
    def start(self):self.run(next(k for k,b in self.blocks.items() if b['opcode']=='event_whenflagclicked'))
    def value(self,name):
        group=self.t['lists'] if any(v[0]==name for v in self.t['lists'].values()) else self.t['variables']
        values=self.lists if group is self.t['lists'] else self.vars
        key=next(k for k,v in group.items() if v[0]==name)
        return values[key]
    def change_initial(self,name,value):
        b=next(b for b in self.blocks.values() if b['opcode']=='data_setvariableto' and b['fields']['VARIABLE'][0]==name)
        b['inputs']['VALUE']=[1,[4 if isinstance(value,int) else 10,str(value)]]

class Tests(unittest.TestCase):
    def test_all_default_projects(self):
        expected={
          'algorithm':{'合計':8,'加算回数':3},'arrays':{'数列':[10,15,20],'長さ':3},
          'linear-search':{'結果':3,'比較回数':3},'binary-search':{'result':4},
          'bubble-sort':{'result':'[1,2,3,3]'},'stack':{'取り出し順':[33,22,11],'top':0},
          'queue':{'取り出し順':[11,22,33,44],'size':0,'head':2,'tail':2},
          'linked-list':{'走査順':[10,20,30]},'tree':{'結果':5,'経路':[8,4,6]},
          'heap':{'ヒープ':[1,5,2,9,8,4],'交換回数':2,'最小値':1},
          'recursion':{'結果':24,'呼出し順':[4,3,2,1],'復帰順':[1,2,3,4]},
          'graph':{'隣接点':[1,4,5]},'graph-search':{'訪問順':[1,2,3,4,5]},
          'merge-sort':{'数列':[1,2,2,3,4,5,7,9]},
          'complexity':{'線形比較':8,'二分比較':4,'線形結果':0,'二分結果':0}}
        for ident,checks in expected.items():
            with self.subTest(ident=ident):
                r=Runner(ident);r.start()
                for name,value in checks.items():self.assertEqual(r.value(name),value,name)
                if ident=='binary-search':self.assertEqual(r.count,{'read':3,'write':1,'swap':0})
                if ident=='bubble-sort':self.assertEqual(r.count,{'read':13,'write':1,'swap':3})
    def test_input_changes(self):
        cases=[
          ('linear-search','key',8,{'結果':0,'比較回数':4}),
          ('binary-search','key',8,{'result':-1}),
          ('tree','key',7,{'結果':0,'経路':[8,4,6]}),
          ('graph','始点',2,{'隣接点':[1,4]}),
          ('graph-search','方式','DFS',{'訪問順':[1,3,5,4,2]})]
        for ident,var,val,checks in cases:
            with self.subTest(ident=ident):
                r=Runner(ident);r.change_initial(var,val);r.start()
                for name,value in checks.items():self.assertEqual(r.value(name),value)
        for n in [1,16,32]:
            r=Runner('complexity');r.change_initial('n',n);r.change_initial('key',n+1);r.start()
            self.assertEqual(r.value('線形比較'),n);self.assertEqual(r.value('二分比較'),n.bit_length())
    def test_practice_variable_panel(self):
        course=json.loads((ROOT/'story/course.json').read_text())
        for lesson in course['lessons']:
            ident=lesson['id']
            with self.subTest(ident=ident):
                with ZipFile(ROOT/f'docs/talk-lessons/{ident}.sb3') as z:
                    sample=json.loads(z.read('project.json'))
                expected=[{'sprite':m['spriteName'],'id':m['id']} for m in sample['monitors']
                          if m['visible'] and m['opcode'] in ('data_variable','data_listcontents')]
                self.assertTrue(expected)
                with ZipFile(ROOT/f'docs/work/{ident}-4.0.sb3') as z:
                    project=json.loads(z.read('project.json'))
                    workspace=json.loads(z.read('tw-plus/workspace.json'))
                self.assertEqual(workspace['slices']['variablePanel']['variables'],expected)
                owners={None if t['isStage'] else t['name']:t for t in project['targets']}
                for item in expected:
                    owner=owners[item['sprite']]
                    self.assertIn(item['id'],owner['variables'] | owner['lists'])
                self.assertFalse(any(m['visible'] for m in project['monitors']
                                     if m['opcode'] in ('data_variable','data_listcontents')))
                self.assertIn('上の「変数」',json.dumps(project,ensure_ascii=False))

    def test_guided_operations(self):
        """操作を頼む台詞は実在のブロックを指し、直後の台詞が結果の図を見せる。"""
        guide=json.loads((ROOT/'story/guide.json').read_text())
        course=json.loads((ROOT/'story/course.json').read_text())
        self.assertEqual({l['id'] for l in course['lessons']},set(guide))
        for ident,steps in guide.items():
            d=json.loads((ROOT/f'story/lessons/{ident}.k4.yml').read_text())
            says=[(k,v) for a in d['scenes']['practice'] for k,v in a.items() if k.endswith('.say')]
            blocks=Runner(ident).blocks
            for i,step in enumerate(steps,1):
                with self.subTest(ident=ident,step=i):
                    at=next(n for n,(_,v) in enumerate(says) if v['anchor']==f'{ident}-guide-{i}-ask')
                    (who,ask),(other,result)=says[at:at+2]
                    self.assertEqual((who,other,result['anchor']),('Pura.say','Moko.say',f'{ident}-guide-{i}-result'))
                    self.assertEqual((ask['text'],result['text']),(step['ask'],step['see']))
                    self.assertEqual(blocks[ask['point']['block']]['opcode'],step['point']['block'])
                    if 'input' in ask['point']:self.assertIn(ask['point']['input'],blocks[ask['point']['block']]['inputs'])
                    svg=(ROOT/'story/lessons'/d['assets'][result['figure']['asset']]['file']).read_text()
                    self.assertIn(f"<title>{step['figure']['title']}</title>",svg,'npm run figures:guide')
                    for e in step['figure'].get('edit',[]):
                        if 'remove' not in e:self.assertIn(f">{e.get('to',e.get('item'))}<",svg)
    def test_glossary_contract(self):
        from html.parser import HTMLParser
        class Links(HTMLParser):
            def __init__(self): super().__init__(); self.ids=[]; self.hrefs=[]
            def handle_starttag(self, tag, attrs):
                a=dict(attrs)
                if 'id' in a: self.ids.append(a['id'])
                if 'href' in a: self.hrefs.append(a['href'])
        glossary=Links(); glossary.feed((ROOT/'docs/glossary.html').read_text())
        talk=Links(); talk.feed((ROOT/'docs/talk-lessons/index.html').read_text())
        terms=json.loads((ROOT/'story/glossary.json').read_text())
        self.assertEqual(len(terms),36)
        self.assertEqual(len(talk.ids),len(set(talk.ids)))
        for term in terms:
            self.assertIn('term-'+term[0],glossary.ids)
            for anchor in term[4]:
                self.assertIn(anchor,talk.ids)
                self.assertIn('talk-lessons/index.html#'+anchor,glossary.hrefs)
        self.assertTrue(all(f'term-{i:02}' in glossary.ids for i in range(1,16)))

    def test_theory_navigation(self):
        page=(ROOT/'docs/talk-lessons/index.html').read_text()
        nav=page.split('</nav>')[0]
        for href in ('theory.html','observation-guide.html'):
            self.assertIn(f'href="../{href}"',nav)
        for chapter in ('11','14','15'):
            card=page.split(f'<article id="chapter-{chapter}">')[1].split('</article>')[0]
            self.assertIn('href="../theory.html#stairs"',card)

    def test_observation_guide(self):
        course=json.loads((ROOT/'story/course.json').read_text())
        self.assertIn({'href':'observation-guide.html','label':'観察パネルの使い方'},course['extras'])
        guide=(ROOT/'docs/observation-guide.html').read_text()
        self.assertIn('src="observation-open.png"',guide)
        self.assertEqual((ROOT/'docs/observation-open.png').read_bytes(),(ROOT/'story/observation-open.png').read_bytes())
        for text in ('配列を観察しよう','観察を開く','記録開始','記録終了','実習','数列','chapter-04','chapter-05'):
            self.assertIn(text,guide)
        page=(ROOT/'docs/talk-lessons/index.html').read_text()
        for chapter in ('04','05'):
            card=page.split(f'<article id="chapter-{chapter}">')[1].split('</article>')[0]
            self.assertIn('href="../observation-guide.html"',card)
    def test_course_contract(self):
        course=json.loads((ROOT/'story/course.json').read_text());self.assertEqual(len(course['lessons']),15)
        acts=json.loads((ROOT/'story/activities.json').read_text())['items'];self.assertEqual(len(acts),30)
        for l in course['lessons']:
            self.assertTrue((ROOT/'story'/l['source']).exists())
            self.assertEqual(len([a for a in acts if a['lesson']==l['id']]),2)
            m=json.loads((ROOT/'story'/l['presentation']).read_text())
            self.assertTrue((ROOT/'docs'/m['project']).exists())
            if (ROOT/'docs/work').exists():
                self.assertTrue((ROOT/'docs/work'/f"{l['id']}-4.0.sb3").exists())
if __name__=='__main__':unittest.main(verbosity=2)
