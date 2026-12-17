// 配置页面公式渲染。输入是书稿中的 TeX，排版完成后为勘误项补充悬浮说明。
window.MathJax = {
  startup: {
    // 等待 MathJax 生成公式节点，保留正文已有的具体勘误说明。
    async pageReady() {
      await MathJax.startup.defaultPageReady();
      for (const item of document.querySelectorAll('mjx-container .erratum')) {
        item.title = '勘误 · 按钢标勘误表校正';
      }
    }
  },
  tex: {
    inlineMath: [["\\(", "\\)"], ["$", "$"]],
    displayMath: [["\\[", "\\]"], ["$$", "$$"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    // 默认扫描所有内容，不限制 class
    // ignoreHtmlClass: ".*|",
    // processHtmlClass: "arithmatex"
  }
};
