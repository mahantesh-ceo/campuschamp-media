// Episode 9 "Find the bug": same tight pacing as Episodes 1-8, with a long hold on the hand-over.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'p3',
    beats: {
      'p3-01': { pre: 0.8, post: 0.6, gap: 0.3 },
      'p3-02': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-03': { pre: 0.2, post: 0.8, gap: 0.3 },
      'p3-04': { pre: 0.2, post: 0.7, gap: 0.3 },
      'p3-05': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
