// Episode 1 "What is a program?" (approved sample style): tight, energetic pacing, short lead-ins and holds.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'c1',
    beats: {
      'c1-01': { pre: 1.6, post: 0.3 },
      'c1-02': { pre: 0.1, post: 0.3, gap: [0.35, 0.35] },
      'c1-03': { pre: 0.1, post: 0.5, gap: 0.3 },
      'c1-04': { pre: 0.5, post: 0.5 },
      'c1-05': { pre: 0.1, post: 0.4, gap: 0.22 },
      'c1-06': { pre: 0.1, post: 0.3, gap: 0.3 },
      'c1-07': { pre: 0.1, post: 0.5, chunks: ['Tell it, make a label, and it just freezes.', 'Which drug?', 'How much?', 'How often?', 'It has no idea.'], gap: [0.3, 0.12, 0.12, 0.3] },
      'c1-08': { pre: 0.2, post: 0.3, gap: [0.25, 0.18, 0.18, 0.18] },
      'c1-09': { pre: 0.1, post: 0.6, gap: 0.2 },
      'c1-10': { pre: 0.2, post: 0.3, gap: [0.25, 0.2, 0.15] },
      'c1-11': { pre: 0.1, post: 0.5, gap: [0.35, 0.15, 0.2] },
      'c1-12': { pre: 0.1, post: 0.5, gap: [0.25, 0.3] },
      'c1-13': { pre: 0.3, post: 0.6, gap: [0.2, 0.35] },
      'c1-14': { pre: 0.2, post: 0.3, gap: [0.25, 0.25] },
      'c1-15': { pre: 0.1, post: 0.4, gap: [0.2, 0.2] },
      'c1-16': { pre: 0.2, post: 0.5, gap: 0.3 },
      'c1-17': { pre: 0.3, post: 2.6, gap: [0.3, 0.4] },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
