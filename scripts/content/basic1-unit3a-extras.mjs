// Extra topic for Basic 1 / Unit 3 taken from the coursebook page 3A Simple present (I, you, we, they).
// (3A Food and drink is covered in basic1-unit3-extras.mjs.) Listening / speaking cards live in listening-speaking.mjs.
const img = (name) => `/img/simple-present/${name}.svg`
const food = (name) => `/img/food/${name}.svg`

const pictureSorts = {
  type: {
    prompt: 'What kind of sentence is "{word}"?',
    options: ['Affirmative (+)', "Negative (− don't)", 'Question (Do…?)', 'Short answer / subject'],
    explain: '"{Word}" → {value}.',
  },
  subject: {
    prompt: 'Which subject goes with "{word}"?',
    options: ['I', 'you', 'we', 'they'],
    explain: '"{Word}" → {value}.',
  },
}

const pictures = [
  ['I drink coffee for breakfast.', food('coffee'), { type: 'Affirmative (+)', subject: 'I' }],
  ['We eat a lot of fruit.', food('fruit'), { type: 'Affirmative (+)', subject: 'we' }],
  ["My parents don't like tea.", food('tea'), { type: "Negative (− don't)", subject: 'they' }],
  ["They don't eat meat.", food('meat'), { type: "Negative (− don't)", subject: 'they' }],
  ['Do you like fish?', food('fish'), { type: 'Question (Do…?)', subject: 'you' }],
  ["We don't drink coffee.", img('negative'), { type: "Negative (− don't)", subject: 'we' }],
  ['Do you have a big breakfast?', img('question'), { type: 'Question (Do…?)', subject: 'you' }],
  ["Yes, I do. / No, I don't.", img('short-answer'), { type: 'Short answer / subject', subject: 'I' }],
  ['I have a big breakfast.', img('affirmative'), { type: 'Affirmative (+)', subject: 'I' }],
  ['I', img('i'), { type: 'Short answer / subject', subject: 'I' }],
  ['we', img('we'), { type: 'Short answer / subject', subject: 'we' }],
  ['they', img('they'), { type: 'Short answer / subject', subject: 'they' }],
]

export default {
  '3A - Grammar: Simple Present (I, you, we, they)': {
    pictureSorts,
    pictures,
    q: [
      ['We use the simple present to talk about ___.', ['facts and routines', 'actions happening now', 'the past', 'future plans'], 0],
      ['I ___ coffee for breakfast.', ['drink', 'drinks', 'drinking', 'am drink'], 0],
      ['We ___ a lot of fruit.', ['eat', 'eats', 'eating', 'are eat'], 0],
      ["We form negatives with ___ + base form of the verb.", ["don't", "doesn't", "isn't", 'not'], 0],
      ["My parents ___ like tea.", ["don't", "doesn't", "aren't", 'not'], 0],
      ["They ___ meat.", ["don't eat", "don't eats", "doesn't eat", 'not eat'], 0],
      ['We form questions with ___ + subject + base form.', ['do', 'does', 'are', 'is'], 0],
      ['___ you like fish?', ['Do', 'Does', 'Are', 'Is'], 0],
      ['___ they have breakfast?', ['Do', 'Does', 'Are', 'Have'], 0],
      ['I ___ a big breakfast.', ['have', 'has', 'having', 'am have'], 0],
      ['You ___ a lot of fruit.', ['eat', 'eats', 'eating', 'is eat'], 0],
      ["We ___ drink coffee.", ["don't", "doesn't", "no", "aren't"], 0],
      ["They ___ like cheese.", ["don't", "doesn't", "isn't", 'not'], 0],
      ['Do you have a big breakfast? – Yes, I ___.', ['do', 'have', 'am', 'does'], 0],
      ['Do you have a big breakfast? – No, I ___.', ["don't", "haven't", "am not", "doesn't"], 0],
      ['Do they eat fish? – Yes, they ___.', ['do', 'eat', 'are', 'does'], 0],
      ['Do they eat fish? – No, they ___.', ["don't", "doesn't", "aren't", "not"], 0],
      ["don't = ___", ['do not', 'does not', 'did not', 'is not'], 0],
      ['Which is correct?', ['Do you like pizza?', 'You like pizza?', 'Like you pizza?', 'Do you likes pizza?'], 0],
      ['Which is correct?', ["I don't eat meat.", "I don't eats meat.", "I not eat meat.", "I doesn't eat meat."], 0],
      ['Look! We use the verb ___ with breakfast, lunch and dinner.', ['have', 'do', 'make', 'take'], 0],
      ['What do you ___ for breakfast?', ['have', 'do', 'make', 'take'], 0],
      ['I ___ coffee for breakfast. I ___ a sandwich for lunch.', ['have / have', 'has / has', 'do / do', 'am / am'], 0],
      ['The base form of the verb never changes with I, you, we, ___.', ['they', 'he', 'she', 'it'], 0],
    ],
    s: [
      ['I drink coffee for breakfast.', true],
      ['We eat a lot of fruit.', true],
      ["My parents don't like tea.", true],
      ["They don't eat meat.", true],
      ['Do you like fish?', true],
      ['Do they have breakfast?', true],
      ['I have a big breakfast.', true],
      ["We don't drink coffee.", true],
      ["Yes, I do. / No, I don't.", true],
      ["Yes, they do. / No, they don't.", true],
      ['I have fish for dinner.', true],
      ['I drinks coffee for breakfast.', false, 'I drink coffee for breakfast.', 'No -s with I.'],
      ['We eats a lot of fruit.', false, 'We eat a lot of fruit.', 'No -s with we.'],
      ["My parents doesn't like tea.", false, "My parents don't like tea.", "they → don't."],
      ["They don't eats meat.", false, "They don't eat meat.", "don't + base form."],
      ['You like fish?', false, 'Do you like fish?', 'Questions need Do.'],
      ['Does they have breakfast?', false, 'Do they have breakfast?', 'they → Do.'],
      ['Do you have a big breakfast? – Yes, I have.', false, 'Yes, I do.', 'Short answer with do.'],
      ["Do they eat fish? – No, they not.", false, "No, they don't.", "Use don't."],
      ['I not drink coffee.', false, "I don't drink coffee.", "Negative: don't."],
      ['I take breakfast at 8:00.', false, 'I have breakfast at 8:00.', 'have breakfast / lunch / dinner.'],
      ['Are you like pizza?', false, 'Do you like pizza?', 'Do, not are.'],
    ],
  },
}
