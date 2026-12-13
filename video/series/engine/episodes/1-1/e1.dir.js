// Episode 6 "When Python gets stuck": same tight pacing as Episodes 1-5, with room after each red message.
(function (root) {
  const DIR = {
    lesson: '1-1', bite: 'e1',
    beats: {
      'e1-01': { pre: 0.8, post: 0.5, gap: 0.3 },
      'e1-02': { pre: 0.2, post: 0.6, gap: 0.3 },
      'e1-03': { pre: 0.2, post: 0.6, gap: 0.3 },
      'e1-04': { pre: 0.2, post: 0.8, gap: 0.3 },
      'e1-05': { pre: 0.1, post: 0.6, gap: 0.3 },
      'e1-06': { pre: 0.2, post: 0.6, gap: 0.3 },
      'e1-07': { pre: 0.1, post: 0.6, gap: 0.3 },
      'e1-08': { pre: 0.2, post: 0.5, gap: 0.3 },
      'e1-09': { pre: 0.2, post: 0.8, gap: 0.3 },
      'e1-10': { pre: 0.2, post: 0.5, gap: 0.3 },
      'e1-11': { pre: 0.1, post: 0.8, gap: 0.3 },
      'e1-12': { pre: 0.2, post: 0.7, gap: 0.3 },
      'e1-13': { pre: 0.2, post: 0.7, gap: 0.3 },
      'e1-14': { pre: 0.2, post: 0.8, gap: 0.3 },
      'e1-15': { pre: 0.2, post: 0.6, gap: 0.3 },
      'e1-16': { pre: 0.2, post: 0.6, gap: 0.3 },
      'e1-17': { pre: 0.2, post: 0.7, gap: 0.3 },
      'e1-18': { pre: 0.2, post: 0.5, gap: 0.3 },
      'e1-19': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
