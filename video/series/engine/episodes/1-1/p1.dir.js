// Episode 7 "Say hello": same tight pacing as Episodes 1-6, with room after the red message and a long hold on the hand-over.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'p1',
    beats: {
      'p1-01': { pre: 0.8, post: 0.5, gap: 0.3 },
      'p1-02': { pre: 0.2, post: 0.6, gap: 0.3 },
      'p1-03': { pre: 0.2, post: 0.6, gap: 0.3 },
      'p1-04': { pre: 0.2, post: 0.8, gap: 0.3 },
      'p1-05': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-06': { pre: 0.2, post: 0.6, gap: 0.3 },
      'p1-07': { pre: 0.2, post: 0.8, gap: 0.3 },
      'p1-08': { pre: 0.2, post: 0.6, gap: 0.3 },
      'p1-09': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
