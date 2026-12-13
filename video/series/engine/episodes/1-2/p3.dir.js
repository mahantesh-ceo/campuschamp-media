// Chapter 1.2, Episode 10 "Fix the old tutorial code" (practice): same tight pacing; held beats on the error, its last line, the pharmacy, the target and the clue, long hold on the close.
(function (root) {
  const DIR = {
    lesson: '1-2', bite: 'p3',
    beats: {
      'p3-01': { pre: 0.8, post: 0.7, gap: 0.3 },
      'p3-02': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-03': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-04': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p3-05': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p3-06': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-07': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-08': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-09': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p3-10': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-11': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p3-12': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p3-13': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-14': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
