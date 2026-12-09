// Style sample k1: tight, energetic pacing (Kurzgesagt-like): short lead-ins, short holds.
(function (root) {
  const DIR = {
    lesson: 'sample', bite: 'k1',
    beats: {
      'k-01': { pre: 2.4, post: 0.5 },
      'k-02': { pre: 0.1, post: 0.4, gap: 0.22 },
      'k-03': { pre: 0.1, post: 0.3, gap: 0.3 },
      'k-04': { pre: 0.1, post: 0.5, chunks: ['Tell it, make a label, and it just freezes.', 'Which drug?', 'How much?', 'How often?', 'It has no idea.'], gap: [0.3, 0.12, 0.12, 0.3] },
      'k-05': { pre: 0.2, post: 0.3, gap: [0.25, 0.18, 0.18, 0.18] },
      'k-06': { pre: 0.1, post: 0.6, gap: 0.2 },
      'k-07': { pre: 0.2, post: 0.6, gap: [0.2, 0.35] },
      'k-08': { pre: 0.2, post: 0.4, gap: [0.25, 0.25] },
      'k-09': { pre: 0.1, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
