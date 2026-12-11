// Line by Line: who speaks and how. Shared by every episode (node and browser).
// Voices are Sarvam Bulbul v4-flash English personas, chosen by audition (see README.md).
(function (root) {
  const CAST = {
    voices: {
      host: { voice: 'shubh_en_narration', pace: 1.12, temperature: 0.6, label: 'Narrator' },
      narrator: { voice: 'shubh_en_audiobook', pace: 0.93, temperature: 0.55, label: 'Narrator' },
      meera: { voice: 'ishita_en_stories', pace: 0.98, temperature: 0.6, label: 'Meera' },
      leela: { voice: 'chandrika_en_stories', pace: 0.92, temperature: 0.5, label: "Leela ma'am" },
    },
    // spoken forms the voice model gets wrong when read literally (checked by speech-to-text)
    say: [
      [/B\.Pharm/g, 'B Pharm'],
      [/\?!/g, '?'],
      [/\bNumPy\b/g, 'Num Pie'],
      [/\bPandas\b/g, 'Pan-das'],
      [/\bMatplotlib\b/g, 'Mat plot lib'],
      [/\b1991\b/g, 'nineteen ninety-one'],
    ],
    // default pacing (seconds): lead-in before the first word, hold after the last, pause between sentences
    pre: 0.3, post: 0.5, gap: 0.34,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = CAST; else root.CAST = CAST;
})(typeof self !== 'undefined' ? self : this);
