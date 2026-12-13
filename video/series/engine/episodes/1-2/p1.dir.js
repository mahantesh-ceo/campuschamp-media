// Chapter 1.2, Episode 8 "Your first IDE message" (practice): same tight pacing; held beats on the exact-output rules, the match and the red-message tip, long hold on the close.
(function (root) {
  const DIR = {
    lesson: '1-2', bite: 'p1',
    beats: {
      'p1-01': { pre: 0.8, post: 0.7, gap: 0.3 },
      'p1-02': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-03': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p1-04': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p1-05': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-06': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-07': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-08': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-09': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p1-10': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p1-11': { pre: 0.2, post: 1.0, gap: 0.3 },
      'p1-12': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
