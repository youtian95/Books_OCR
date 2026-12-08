/**
 * 读取已渲染的规范页面，按条款标题归拢正文，再为页面添加返回上一处的按钮。
 */

(function() {
    'use strict';

    /**
     * 将三级编号标题与下一处同级或更高标题之间的正文放入一个内容框。
     */
    function groupClauseContent() {
        const headings = document.querySelectorAll('.md-content__inner > :is(h1, h2, h3, h4)');
        const clauseId = /^sec-(?:[A-Z]|\d+)\.\d+\.\d+$/;

        for (const [index, heading] of headings.entries()) {
            const nextHeading = headings[index + 1];
            const first = heading.nextElementSibling;
            if (!clauseId.test(heading.id) || !first || first === nextHeading) continue;

            const content = document.createElement('div');
            content.className = 'clause-content';
            heading.after(content);

            // 移动已有节点，保留公式、引用锚点及图表的内部结构。
            while (content.nextSibling && content.nextSibling !== nextHeading) {
                content.append(content.nextSibling);
            }
        }
    }

    /**
     * 初始化返回上一页的悬浮按钮
     */
    function initBackButton() {
        var backBtn = document.createElement('button');
        backBtn.innerHTML = '↩';
        backBtn.className = 'md-fab md-fab--bottom-left'; // 使用 Material 的样式类
        
        // 设置样式
        backBtn.style.cssText = `
            position: fixed; 
            bottom: 60px; 
            left: 20px; 
            z-index: 100; 
            font-size: 24px; 
            width: 40px; 
            height: 40px; 
            border-radius: 50%; 
            border: none; 
            background-color: var(--md-primary-fg-color); 
            color: var(--md-primary-bg-color); 
            cursor: pointer; 
            box-shadow: 0 2px 5px rgba(0,0,0,0.3); 
            display: none; 
            align-items: center; 
            justify-content: center;
        `;
        backBtn.title = "返回上一处 (Alt + ←)";
        
        document.body.appendChild(backBtn);

        // 监听点击事件
        backBtn.addEventListener('click', function() {
            history.back();
        });

        // 更新按钮可见性
        function updateVisibility() {
            if (window.history.length > 1) {
                backBtn.style.display = 'flex';
            } else {
                backBtn.style.display = 'none';
            }
        }
        
        // 初始化可见性
        updateVisibility();
        
        // 监听 hash 变化（可选，如果需要更精细的控制）
        window.addEventListener('hashchange', updateVisibility);
    }

    /**
     * 主入口
     */
    document.addEventListener("DOMContentLoaded", function() {
        groupClauseContent();
        initBackButton();
    });

})();
