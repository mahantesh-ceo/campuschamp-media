// Episode 5 "Watch it run": same tight pacing as Episodes 1-4, with room after each output line.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'w1',
    beats: {
      'w1-01': { pre: 0.8, post: 0.4, gap: 0.3 },
      'w1-02': { pre: 0.2, post: 0.5, gap: 0.3 },
      'w1-03': { pre: 0.2, post: 0.6, gap: 0.3 },
      'w1-04': { pre: 0.2, post: 0.5, gap: 0.3 },
      'w1-05': { pre: 0.1, post: 0.6, gap: 0.3 },
      'w1-06': { pre: 0.2, post: 0.5, gap: 0.3 },
      'w1-07': { pre: 0.2, post: 0.7, gap: 0.3 },
      'w1-08': { pre: 0.1, post: 0.5, gap: 0.25 },
      'w1-09': { pre: 0.2, post: 0.6, gap: 0.3 },
      'w1-10': { pre: 0.2, post: 0.4, gap: 0.3 },
      'w1-11': { pre: 0.1, post: 0.8, gap: 0.35 },
      'w1-12': { pre: 0.2, post: 0.6, gap: 0.3 },
      'w1-13': { pre: 0.2, post: 1.0, gap: 0.3 },
      'w1-14': { pre: 0.2, post: 0.8, gap: 0.3 },
      'w1-15': { pre: 0.2, post: 2.6, gap: 0.35 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
