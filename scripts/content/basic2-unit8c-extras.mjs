// Extra topic for Basic 2 / Unit 8 taken from the coursebook page 8C Simple past: regular verbs and past time expressions.
// Listening / speaking cards live in listening-speaking.mjs.
const img = (name) => `/img/simple-past/${name}.svg`

const pictureSorts = {
  kind: {
    prompt: 'What does "{word}" show?',
    options: ['A spelling rule for -ed', 'The negative form', 'A past time expression', 'An example sentence'],
    explain: '"{Word}" → {value}.',
  },
  rule: {
    prompt: 'Which rule or pattern is "{word}"?',
    options: ['add -ed / -d', 'change y → -ied or double the consonant', 'didn\'t + base form', 'last / yesterday / ago / in'],
    explain: '"{Word}" → {value}.',
  },
}

const pictures = [
  ['work → worked', img('rule-ed'), { kind: 'A spelling rule for -ed', rule: 'add -ed / -d' }],
  ['dance → danced', img('rule-d'), { kind: 'A spelling rule for -ed', rule: 'add -ed / -d' }],
  ['study → studied', img('rule-ied'), { kind: 'A spelling rule for -ed', rule: 'change y → -ied or double the consonant' }],
  ['play → played', img('rule-yed'), { kind: 'A spelling rule for -ed', rule: 'add -ed / -d' }],
  ['stop → stopped', img('rule-double'), { kind: 'A spelling rule for -ed', rule: 'change y → -ied or double the consonant' }],
  ["I didn't enjoy the movie last night.", img('negative'), { kind: 'The negative form', rule: 'didn\'t + base form' }],
  ['last night / last week / last year', img('last'), { kind: 'A past time expression', rule: 'last / yesterday / ago / in' }],
  ['yesterday morning / afternoon / evening', img('yesterday'), { kind: 'A past time expression', rule: 'last / yesterday / ago / in' }],
  ['two days ago / five years ago', img('ago'), { kind: 'A past time expression', rule: 'last / yesterday / ago / in' }],
  ['in 1990 / in the 1930s / in the 18th century', img('in'), { kind: 'A past time expression', rule: 'last / yesterday / ago / in' }],
  ['My brother worked as a waiter in London for two years.', img('waiter'), { kind: 'An example sentence', rule: 'add -ed / -d' }],
  ["My brother wanted a bike for his birthday.", img('bike'), { kind: 'An example sentence', rule: 'add -ed / -d' }],
]

export default {
  '8C - Grammar: Simple Past: Regular Verbs & Past Time Expressions': {
    pictureSorts,
    pictures,
    q: [
      ['We use the simple past to talk about ___ actions and situations in the past.', ['completed', 'continuing', 'future', 'habitual present'], 0],
      ['With regular verbs, we add ___ to the base form of the verb.', ['-ed', '-ing', '-s', '-er'], 0],
      ['work → ___', ['worked', 'workd', 'worket', 'workied'], 0],
      ['dance → ___ (verb ends in -e)', ['danced', 'danceed', 'dancied', 'dansed'], 0],
      ['study → ___ (consonant + y)', ['studied', 'studyed', 'studed', 'studyd'], 0],
      ['play → ___ (vowel + y)', ['played', 'plaied', 'playd', 'pleyed'], 0],
      ['stop → ___ (consonant + vowel + consonant)', ['stopped', 'stoped', 'stopt', 'stopied'], 0],
      ['plan → ___', ['planned', 'planed', 'plannied', 'plant'], 0],
      ['We make the negative form of regular verbs with ___ + base form.', ["didn't", "doesn't", "don't", "wasn't"], 0],
      ["I ___ the movie last night.", ["didn't enjoy", "didn't enjoyed", "don't enjoyed", "not enjoyed"], 0],
      ['In his last job, Tony ___ at a bank.', ['worked', 'works', 'working', 'work'], 0],
      ['We ___ to the news on the radio.', ['listened', 'listen', 'listening', 'listens'], 0],
      ['She ___ in Berlin in a great apartment.', ['lived', 'lives', 'living', 'live'], 0],
      ['Lena ___ to go out, but her friends were busy.', ['wanted', 'wants', 'wanting', 'want'], 0],
      ['They ___ tennis in the park yesterday.', ['played', 'plaied', 'play', 'plays'], 0],
      ['My parents ___ a movie online last night.', ['watched', 'watch', 'watching', 'watches'], 0],
      ['I ___ reading my new book on the weekend.', ['enjoyed', 'enjoyd', 'enjoied', 'enjoy'], 0],
      ['I ___ Spanish in Mexico a few years ago.', ['studied', 'studyed', 'study', 'studies'], 0],
      ['Emma called me ___ morning.', ['yesterday', 'last', 'ago', 'in'], 0],
      ['Cameron stayed with us ___ night.', ['last', 'yesterday', 'ago', 'in'], 0],
      ['We moved to Chicago eight years ___.', ['ago', 'last', 'yesterday', 'in'], 0],
      ['My dad opened a restaurant ___ the 1980s.', ['in', 'on', 'at', 'ago'], 0],
      ['___ 1969, a person walked on the moon for the first time.', ['In', 'On', 'At', 'Ago'], 0],
      ['Look! We can say ___.', ['"yesterday evening" or "last evening"', 'only "yesterday evening"', 'only "last evening"', '"ago evening"'], 0],
    ],
    s: [
      ['My brother worked as a waiter in London for two years.', true],
      ['In the past, children played with traditional toys.', true],
      ['I finished my exams last month.', true],
      ['I enjoyed the meal.', true],
      ["I didn't enjoy the movie last night.", true],
      ['We watched the movie together.', true],
      ["We didn't watch TV.", true],
      ['I played tennis yesterday morning.', true],
      ['I moved to Spain seven years ago.', true],
      ['In the 1920s, clothes were very different from now.', true],
      ['Carmen finished college four months ago.', true],
      ['I visited China in 2013.', true],
      ['My brother wantted a bike for his birthday.', false, 'My brother wanted a bike…', 'Just add -ed.'],
      ['She studyed Spanish in Mexico.', false, 'She studied Spanish…', 'Consonant + y → -ied.'],
      ['The bus stoped at the station.', false, 'The bus stopped…', 'Double the consonant.'],
      ['We danceed all night.', false, 'We danced all night.', 'Ends in -e → add -d.'],
      ["Lucas didn't finished his homework last night.", false, "Lucas didn't finish his homework…", "didn't + base form."],
      ["My brother not wanted to go to the movies last night.", false, "My brother didn't want to go…", "Use didn't."],
      ['We moved to Chicago ago eight years.', false, 'We moved to Chicago eight years ago.', 'ago goes after the time.'],
      ['Emma called me last morning.', false, 'Emma called me yesterday morning.', 'yesterday + morning / afternoon.'],
      ['My family lived in Australia on the 1970s.', false, '…in the 1970s.', 'in + years / decades.'],
      ['I played tennis the last week.', false, 'I played tennis last week.', 'No "the" before last.'],
    ],
  },
}
