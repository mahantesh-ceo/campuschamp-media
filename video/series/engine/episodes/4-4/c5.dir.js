// Chapter 4.4 film "Missing values: drop them or fill them?": held beats on the guesses and the exam note; long hold on the close.
(function (root) {
  const DIR = {
    lesson: '4-4', bite: 'c5',
    beats: {
      'c5-01': { pre: 0.8, post: 1.4, gap: 0.3 },
      'c5-02': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c5-03': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c5-04': { pre: 0.2, post: 2.4, gap: 0.3 },
      'c5-05': { pre: 0.2, post: 1.7, gap: 0.3 },
      'c5-06': { pre: 0.2, post: 2.4, gap: 0.3 },
      'c5-07': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c5-08': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c5-09': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c5-10': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c5-11': { pre: 0.2, post: 1.7, gap: 0.3 },
      'c5-12': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c5-13': { pre: 0.2, post: 1.7, gap: 0.3 },
      'c5-14': { pre: 0.2, post: 1.8, gap: 0.3 },
      'c5-15': { pre: 0.2, post: 2.8, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
