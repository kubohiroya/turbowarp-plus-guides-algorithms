import {t} from './words.mjs'
// Count calls, table additions and matrix products separately.
export function stairs(n) {
  if (!Number.isInteger(n) || n < 0 || n > 16) throw Error(t('0〜16の整数を選んでください'))
  let calls = 0, products = 0
  const visits = Array(n+1).fill(0)
  function rec(k) {
    calls++
    visits[k]++
    return k < 2 ? 1 : rec(k-1)+rec(k-2)
  }
  const table = [1]
  if (n) table.push(1)
  while (table.length <= n) table.push(table.at(-1)+table.at(-2))
  const Q = [1,1,1,0], powers = []
  function mul([a,b,c,d],[e,f,g,h]) {
    products++
    return [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h]
  }
  function power(k) {
    if (!k) return [1,0,0,1]
    const half = power(Math.floor(k/2))
    const square = mul(half,half)
    powers.push(k)
    return k%2 ? mul(square,Q) : square
  }
  return {recursive:rec(n),dp:table[n],divide:power(n)[0],calls,visits,table,powers,products}
}

export function parity(input) {
  if (/[^01]/.test(input)) throw Error(t('文字集合外　0 と 1 だけを入力してください'))
  let odd = false
  const states = [t('偶')]
  for (const symbol of input) {
    if (symbol === '1') odd = !odd
    states.push(odd ? t('奇') : t('偶'))
  }
  return states.join(' → ') + (odd ? t('　不受理') : t('　受理'))
}

// The grammar and evaluator are deliberately local to the lesson.
export function inspect(source) {
  const log = [], tokens = []
  function fail(kind,pos,msg) { throw Error(t('{0}（{1}文字目） {2}',kind,pos+1,msg)) }
  try {
    if (source.length > 160) throw Error(t('入力は160文字以内です'))
    const lexer = /\s+|[a-z]+|[0-9]+|[()+*/=]/y
    for (let pos=0; pos<source.length;) {
      lexer.lastIndex = pos
      const word = lexer.exec(source)?.[0]
      if (!word) fail(t('字句エラー'),pos,t('使えない文字 {0}',source[pos]))
      if (word.trim()) tokens.push({word,pos})
      pos += word.length
    }
    log.push(t('字句　{0}',tokens.map(token=>token.word).join(' | ')))
    const end = t('終端')
    tokens.push({word:end,pos:source.length})
    let i = 0
    const peek = () => tokens[i].word
    function take(expected) {
      if (expected && peek() !== expected) fail(t('構文エラー'),tokens[i].pos,t('{0} が必要',expected))
      return tokens[i++]
    }
    const identifier = w => /^[a-z]+$/.test(w) && !['let','in','true','false'].includes(w)
    function atom() {
      const node = take()
      if (node.word === '(') {
        const value = expr()
        take(')')
        return value
      }
      if (identifier(node.word) || /^(true|false|[0-9]+)$/.test(node.word)) return node
      fail(t('構文エラー'),node.pos,t('数・真偽値・名前・括弧が必要'))
    }
    function binary(next,operators) {
      let left = next()
      while (operators.includes(peek())) left = {...take(),left,right:next()}
      return left
    }
    function expr() {
      if (peek() !== 'let') return binary(()=>binary(atom,['*','/']),['+'])
      const node = take(), name = take()
      if (!identifier(name.word)) fail(t('構文エラー'),name.pos,t('変数名が必要'))
      take('=')
      const left = expr()
      take('in')
      return {...node,name:name.word,left,right:expr()}
    }
    const tree = expr()
    take(end)
    function draw(node) {
      return node.left ? '('+node.word+(node.name?' '+node.name:'')+' '+draw(node.left)+' '+draw(node.right)+')' : node.word
    }
    log.push(t('構文木　{0}',draw(tree)))
    function walk(node,env,typing) {
      const {word:w,pos} = node
      if (w === 'let') {
        const value = walk(node.left,env,typing)
        if (!typing) log.push(t('束縛　{0} = {1}',node.name,value))
        return walk(node.right,new Map(env).set(node.name,value),typing)
      }
      if (node.left) {
        const a = walk(node.left,env,typing), b = walk(node.right,env,typing)
        if (typing) {
          if (a !== '数' || b !== '数') fail(t('型エラー'),pos,t('左右に数が必要'))
          return '数'
        }
        if (w === '/' && b === 0) fail(t('ゼロ除算'),pos,t('分母が0'))
        const result = w === '+' ? a+b : w === '*' ? a*b : a/b
        log.push(a+' '+w+' '+b+' → '+result)
        return result
      }
      if (/^\d/.test(w)) return typing ? '数' : Number(w)
      if (w === 'true' || w === 'false') return typing ? '真偽' : w === 'true'
      if (!env.has(w)) fail(t('名前エラー'),pos,t('{0} は範囲外',w))
      if (!typing) log.push(t('参照　{0} → {1}',w,env.get(w)))
      return env.get(w)
    }
    log.push(t('型　{0}',t(walk(tree,new Map(),true))))
    log.push(t('答え　{0}',walk(tree,new Map(),false)))
  } catch (error) {
    log.push(error.message)
  }
  return log.join('\n')
}
