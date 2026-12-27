// Chapter 2.3 film "The for loop: adding up": held beats on the guesses and the exam note; long hold on the close.
(function (root) {
  const DIR = {
    lesson: '2-3', bite: 'c4',
    beats: {
      'c4-01': { pre: 0.8, post: 1.0, gap: 0.3 },
      'c4-02': { pre: 0.2, post: 1.2, gap: 0.3 },
      'c4-03': { pre: 0.2, post: 1.3, gap: 0.3 },
      'c4-04': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c4-05': { pre: 0.2, post: 1.2, gap: 0.3 },
      'c4-06': { pre: 0.2, post: 1.3, gap: 0.3 },
      'c4-07': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c4-08': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c4-09': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c4-10': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c4-11': { pre: 0.2, post: 2.4, gap: 0.3 },
      'c4-12': { pre: 0.2, post: 1.6, gap: 0.3 },
      'c4-13': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c4-14': { pre: 0.2, post: 1.5, gap: 0.3 },
      'c4-15': { pre: 0.2, post: 2.0, gap: 0.3 },
      'c4-16': { pre: 0.2, post: 1.8, gap: 0.3 },
      'c4-17': { pre: 0.2, post: 1.4, gap: 0.3 },
      'c4-18': { pre: 0.2, post: 1.8, gap: 0.3 },
      'c4-19': { pre: 0.2, post: 2.8, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
