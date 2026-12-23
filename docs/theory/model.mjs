// Count calls, table additions and matrix products separately.
export function stairs(n) {
  if (!Number.isInteger(n) || n < 0 || n > 16) throw Error('0〜16の整数を選んでください')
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
  if (/[^01]/.test(input)) throw Error('文字集合外　0 と 1 だけを入力してください')
  let odd = false
  const states = ['偶']
  for (const symbol of input) {
    if (symbol === '1') odd = !odd
    states.push(odd ? '奇' : '偶')
  }
  return states.join(' → ') + (odd ? '　不受理' : '　受理')
}

// The grammar and evaluator are deliberately local to the lesson.
export function inspect(source) {
  const log = [], tokens = []
  function fail(kind,pos,msg) { throw Error(kind+'（'+(pos+1)+'文字目） '+msg) }
  try {
    if (source.length > 160) throw Error('入力は160文字以内です')
    const lexer = /\s+|[a-z]+|[0-9]+|[()+*/=]/y
    for (let pos=0; pos<source.length;) {
      lexer.lastIndex = pos
      const word = lexer.exec(source)?.[0]
      if (!word) fail('字句エラー',pos,'使えない文字 '+source[pos])
      if (word.trim()) tokens.push({word,pos})
      pos += word.length
    }
    log.push('字句　'+tokens.map(t=>t.word).join(' | '))
    tokens.push({word:'終端',pos:source.length})
    let i = 0
    const peek = () => tokens[i].word
    function take(expected) {
      if (expected && peek() !== expected) fail('構文エラー',tokens[i].pos,expected+' が必要')
      return tokens[i++]
    }
    const identifier = w => /^[a-z]+$/.test(w) && !['let','in','true','false'].includes(w)
    function atom() {
      const t = take()
      if (t.word === '(') {
        const value = expr()
        take(')')
        return value
      }
      if (identifier(t.word) || /^(true|false|[0-9]+)$/.test(t.word)) return t
      fail('構文エラー',t.pos,'数・真偽値・名前・括弧が必要')
    }
    function binary(next,operators) {
      let left = next()
      while (operators.includes(peek())) left = {...take(),left,right:next()}
      return left
    }
    function expr() {
      if (peek() !== 'let') return binary(()=>binary(atom,['*','/']),['+'])
      const t = take(), name = take()
      if (!identifier(name.word)) fail('構文エラー',name.pos,'変数名が必要')
      take('=')
      const left = expr()
      take('in')
      return {...t,name:name.word,left,right:expr()}
    }
    const tree = expr()
    take('終端')
    function draw(t) {
      return t.left ? '('+t.word+(t.name?' '+t.name:'')+' '+draw(t.left)+' '+draw(t.right)+')' : t.word
    }
    log.push('構文木　'+draw(tree))
    function walk(t,env,typing) {
      const {word:w,pos} = t
      if (w === 'let') {
        const value = walk(t.left,env,typing)
        if (!typing) log.push('束縛　'+t.name+' = '+value)
        return walk(t.right,new Map(env).set(t.name,value),typing)
      }
      if (t.left) {
        const a = walk(t.left,env,typing), b = walk(t.right,env,typing)
        if (typing) {
          if (a !== '数' || b !== '数') fail('型エラー',pos,'左右に数が必要')
          return '数'
        }
        if (w === '/' && b === 0) fail('ゼロ除算',pos,'分母が0')
        const result = w === '+' ? a+b : w === '*' ? a*b : a/b
        log.push(a+' '+w+' '+b+' → '+result)
        return result
      }
      if (/^\d/.test(w)) return typing ? '数' : Number(w)
      if (w === 'true' || w === 'false') return typing ? '真偽' : w === 'true'
      if (!env.has(w)) fail('名前エラー',pos,w+' は範囲外')
      if (!typing) log.push('参照　'+w+' → '+env.get(w))
      return env.get(w)
    }
    log.push('型　'+walk(tree,new Map(),true))
    log.push('答え　'+walk(tree,new Map(),false))
  } catch (error) {
    log.push(error.message)
  }
  return log.join('\n')
}
