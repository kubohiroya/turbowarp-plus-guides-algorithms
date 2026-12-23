"""Build the four worked examples with native Scratch blocks."""
import hashlib
import json
from zipfile import ZipFile, ZipInfo


def examples(path):
    blocks={}
    variables={k:[k,0] for k in ['答え','外のx','内のx','分母','前','次','一時']}
    lists={}
    def block(op,fields=None,**args):
        key = 'b'+str(len(blocks))
        slots = {}
        blocks[key] = dict(opcode=op,inputs=slots,fields=fields or {},parent=None,next=None,shadow=False,topLevel=False)
        for name,v in args.items():
            if isinstance(v,tuple):
                child, = v
                blocks[child]['parent'] = key
                slots[name] = [2,child] if name.startswith('SUBSTACK') or name in ('CONDITION','OPERAND') else [3,child,[10,'']]
            elif v in variables:
                slots[name] = [3,[12,v,v],[10,'']]
            else:
                slots[name] = [1,[4 if isinstance(v,int) else 10,str(v)]]
        return (key,)


    def chain(*nodes):
        for (a,),(b,) in zip(nodes,nodes[1:]):
            blocks[a]['next'] = b
            blocks[b]['parent'] = a
        return nodes[0]


    def put(k,v):
        return block('data_setvariableto',{'VARIABLE':[k,k]},VALUE=v)


    def compare(op,x,y):
        return block('operator_'+op,OPERAND1=x,OPERAND2=y)


    def script(x,*nodes):
        blocks[chain(*nodes)[0]].update(topLevel=True,x=x,y=30)



    def op(name,a,b):
        return block('operator_'+name,NUM1=a,NUM2=b)

    def reset():
        return [put(k,0) for k in variables]

    def case(key,*commands):
        script(420*int(key),block('event_whenkeypressed',{'KEY_OPTION':[key,None]}),*reset(),*commands)

    script(0,block('event_whenflagclicked'),*reset())
    case('1',put('答え',op('add',2,op('multiply',3,4))))
    case('2',put('外のx',2),put('内のx',5),put('答え',op('add',op('multiply','内のx',2),'外のx')))
    case('3',put('分母',0),block('control_if_else',CONDITION=compare('equals','分母',0),
        SUBSTACK=put('答え','ゼロ除算'),SUBSTACK2=put('答え',op('divide',8,'分母'))))
    case('4',put('前',1),put('次',1),block('control_repeat',TIMES=7,SUBSTACK=chain(
        put('一時',op('add','前','次')),put('前','次'),put('次','一時'))),put('答え','次'))
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360">
    <rect width="480" height="360" fill="#e4f4fc"/>
    <g font-family="sans-serif" font-size="17" fill="#162a55">
    <text x="14" y="28">計算と式の実験室　数字キーで選択</text>
    <text x="14" y="284">1　演算の順序　　　2　同じ名前の変数</text>
    <text x="14" y="320">3　分母の確認　　　4　階段の数え方</text>
    </g></svg>""".encode()
    asset = hashlib.md5(svg,usedforsecurity=False).hexdigest()
    stage = dict(isStage=True,name='Stage',variables=variables,lists=lists,broadcasts={},blocks=blocks,
                 comments={},currentCostume=0,sounds=[],volume=100,layerOrder=0,tempo=60,
                 videoTransparency=50,videoState='off',textToSpeechLanguage=None,
                 costumes=[dict(name='実験',dataFormat='svg',assetId=asset,md5ext=asset+'.svg',
                                bitmapResolution=1,rotationCenterX=240,rotationCenterY=180)])
    monitors = [dict(id=k,mode='default',opcode='data_variable',params={'VARIABLE':k},
                     spriteName=None,value=variables[k][1],width=0,height=0,x=12,y=43+i*31,visible=True,
                     sliderMin=0,sliderMax=100,isDiscrete=True) for i,k in enumerate(variables)]
    project = dict(targets=[stage],monitors=monitors,extensions=[],
                   meta=dict(semver='3.0.0',vm='0.2.0',agent='TurboWarp Plus Guides'))
    with ZipFile(path,'w') as z:
        z.writestr(ZipInfo('project.json'),json.dumps(project,ensure_ascii=False).encode())
        z.writestr(ZipInfo(asset+'.svg'),svg)
