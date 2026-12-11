// Episode 2 "What is a programming language?": same tight, energetic pacing as Episode 1.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'c2',
    beats: {
      'c2-01': { pre: 0.8, post: 0.2, gap: 0.25 },
      'c2-02': { pre: 0.2, post: 0.4, gap: 0.3 },
      'c2-03': { pre: 0.1, post: 0.4, gap: [0.3, 0.15, 0.15] },
      'c2-04': { pre: 0.2, post: 0.3, gap: [0.2, 0.2] },
      'c2-05': { pre: 0.1, post: 0.4, gap: [0.2, 0.25] },
      'c2-06': { pre: 0.1, post: 0.4 },
      'c2-07': { pre: 0.1, post: 0.4, gap: [0.2, 0.25] },
      'c2-08': { pre: 0.2, post: 0.3, gap: [0.25, 0.2] },
      'c2-09': { pre: 0.1, post: 0.5 },
      'c2-10': { pre: 0.1, post: 0.5, gap: 0.3 },
      'c2-11': { pre: 0.1, post: 0.4, gap: [0.2, 0.2] },
      'c2-12': { pre: 0.2, post: 0.3 },
      'c2-13': { pre: 0.1, post: 0.4, chunks: ['Look closely.', 'You can almost read it.', 'Print.', 'Drug, Paracetamol.'], gap: [0.2, 0.3, 0.2] },
      'c2-14': { pre: 0.2, post: 0.4, gap: 0.3 },
      'c2-15': { pre: 0.3, post: 0.3, chunks: ["And there isn't just one bridge.", "There's C.", 'Java.', 'JavaScript.', 'And Python.'], gap: [0.2, 0.15, 0.15, 0.2] },
      'c2-16': { pre: 0.1, post: 0.4, gap: 0.25 },
      'c2-17': { pre: 0.2, post: 2.6, gap: 0.35 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
