'use strict';
/* about: what this is, how it was made, whose it is. The same facts stand in COPYRIGHT.md at the top of the repository */
function about() {
  overview(); const b = openSheet('about', 'About'), p = (t, c) => b.append(el('p', c || '', t)), h = t => b.append(el('h3', '', t));
  p('Emmaus tells the story of the whole Bible in paintings, films and spoken Scripture. The name is a working name.');
  h('What is Scripture, and what is imagined');
  p('The verses on the screen are the Berean Standard Bible, which is in the public domain. The paintings, the films and the faces are made with AI. They are one way to imagine the story, not a record of how it looked.');
  p('A computer voice reads the verses. In 21 passages the voice, and the captions in the films, leave words out or say them wrongly. The words on the screen are right there.');
  h('Whose it is');
  p('© 2026 Arjun (Arjun2908 on GitHub). All rights reserved in the films, the app, its design, and the choice and order of the paintings and texts. Please ask before you copy or publish any of it as your own.');
  p('This claims nothing in the Bible text, or in the work of others named below.');
  h('Work of others');
  p('Berean Standard Bible: public domain. Places: OpenBible.info Bible Geocoding Data, CC BY 4.0. Some positions: © OpenStreetMap contributors, ODbL. Map shapes: Natural Earth, public domain. Voice: the Kokoro model. Letters: Alegreya Sans and Gentium Book Plus, SIL Open Font License.', 'nt');
}
$('ha').onclick = about;
