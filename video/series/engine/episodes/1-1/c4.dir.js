// Episode 4 "How does Python run a program?": same tight pacing as Episodes 1-3, a touch
// more air on the code steps so the amber bar can be followed.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'c4',
    beats: {
      'c4-01': { pre: 0.8, post: 0.3, gap: 0.3 },
      'c4-02': { pre: 0.1, post: 0.5, gap: 0.25 },
      'c4-03': { pre: 0.2, post: 0.6, gap: [0.45, 0.45] },
      'c4-04': { pre: 0.1, post: 0.7, gap: 0.3 },
      'c4-05': { pre: 0.2, post: 0.4, gap: 0.3 },
      'c4-06': { pre: 0.1, post: 0.5, gap: 0.3 },
      'c4-07': { pre: 0.1, post: 0.5 },
      'c4-08': { pre: 0.1, post: 0.8, gap: 0.3 },
      'c4-09': { pre: 0.2, post: 0.6, gap: 0.3 },
      'c4-10': { pre: 0.1, post: 0.8, gap: 0.3 },
      'c4-11': { pre: 0.1, post: 1.0 },
      'c4-12': { pre: 0.1, post: 0.4 },
      'c4-13': { pre: 0.1, post: 0.5 },
      'c4-14': { pre: 0.2, post: 0.6, gap: 0.45 },
      'c4-15': { pre: 0.1, post: 0.5 },
      'c4-16': { pre: 0.1, post: 0.7, gap: 0.3 },
      'c4-17': { pre: 0.1, post: 0.8, gap: 0.3 },
      'c4-18': { pre: 0.2, post: 0.4, gap: 0.3 },
      'c4-19': { pre: 0.1, post: 0.6, gap: [0.35, 0.3] },
      'c4-20': { pre: 0.1, post: 0.9, gap: 0.3 },
      'c4-21': { pre: 0.2, post: 0.6, gap: 0.3 },
      'c4-22': { pre: 0.2, post: 2.6, gap: 0.35 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
