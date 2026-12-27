// Chapter 4.2 film "read_csv: the whole file in a single line": held beats on the guesses and the exam note; long hold on the close.
(function (root) {
  const DIR = {
    lesson: '4-2', bite: 'c1',
    beats: {
      'c1-01': { pre: 0.8, post: 1.4, gap: 0.3 },
      'c1-02': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c1-03': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c1-04': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c1-05': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c1-06': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c1-07': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c1-08': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c1-09': { pre: 0.2, post: 2.4, gap: 0.3 },
      'c1-10': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c1-11': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c1-12': { pre: 0.2, post: 2.4, gap: 0.3 },
      'c1-13': { pre: 0.2, post: 1.7, gap: 0.3 },
      'c1-14': { pre: 0.2, post: 1.7, gap: 0.3 },
      'c1-15': { pre: 0.2, post: 1.8, gap: 0.3 },
      'c1-16': { pre: 0.2, post: 2.8, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
