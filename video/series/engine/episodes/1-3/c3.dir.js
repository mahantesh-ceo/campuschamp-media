// Chapter 1.3, Episode 3 "The four basic data types": tight pacing; held beats on the real NameError, the four-line program and the exam note, long hold on the close.
(function (root) {
  const DIR = {
    lesson: '1-3', bite: 'c3',
    beats: {
      'c3-01': { pre: 0.8, post: 0.7, gap: 0.3 },
      'c3-02': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-03': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-04': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-05': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-06': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-07': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-08': { pre: 0.2, post: 0.7, gap: 0.3 },
      'c3-09': { pre: 0.2, post: 1.0, gap: 0.3 },
      'c3-10': { pre: 0.2, post: 1.0, gap: 0.3 },
      'c3-11': { pre: 0.2, post: 1.0, gap: 0.3 },
      'c3-12': { pre: 0.2, post: 2.6, gap: 0.3 },
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = DIR; else root.EP_DIR = DIR;
})(typeof self !== 'undefined' ? self : this);
