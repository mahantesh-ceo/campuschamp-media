// Chapter 1.6 film "Slicing: a piece of a string": held beats on the two guesses, the cut and the exam note; long hold on the close.
(function (root) {
  const DIR = {
    lesson: '1-6', bite: 'c3',
    beats: {
      'c3-01': { pre: 0.8, post: 0.8, gap: 0.3 },
      'c3-02': { pre: 0.2, post: 1.2, gap: 0.3 },
      'c3-03': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c3-04': { pre: 0.2, post: 1.2, gap: 0.3 },
      'c3-05': { pre: 0.2, post: 1.2, gap: 0.3 },
      'c3-06': { pre: 0.2, post: 2.2, gap: 0.3 },
      'c3-07': { pre: 0.2, post: 1.3, gap: 0.3 },
      'c3-08': { pre: 0.2, post: 1.3, gap: 0.3 },
      'c3-09': { pre: 0.2, post: 1.2, gap: 0.3 },
      'c3-10': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c3-11': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c3-12': { pre: 0.2, post: 2.4, gap: 0.3 },
      'c3-13': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c3-14': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c3-15': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c3-16': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c3-17': { pre: 0.2, post: 1.3, gap: 0.3 },
      'c3-18': { pre: 0.2, post: 1.3, gap: 0.3 },
      'c3-19': { pre: 0.2, post: 1.8, gap: 0.3 },
      'c3-20': { pre: 0.2, post: 1.8, gap: 0.3 },
      'c3-21': { pre: 0.2, post: 2.8, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
