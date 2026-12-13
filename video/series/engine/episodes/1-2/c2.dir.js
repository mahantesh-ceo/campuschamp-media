// Chapter 1.2, Episode 2 "Text editor vs IDE": same tight pacing as Episode 1; held beats after each run and after the analogy, long hold on the close.
(function (root) {
  const DIR = {
    lesson: '1-2', bite: 'c2',
    beats: {
      'c2-01': { pre: 0.8, post: 0.7, gap: 0.3 },
      'c2-02': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-03': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-04': { pre: 0.2, post: 1.0, gap: 0.3 },
      'c2-05': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-06': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-07': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-08': { pre: 0.2, post: 1.0, gap: 0.3 },
      'c2-09': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-10': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-11': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-12': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-13': { pre: 0.2, post: 1.0, gap: 0.3 },
      'c2-14': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c2-15': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
