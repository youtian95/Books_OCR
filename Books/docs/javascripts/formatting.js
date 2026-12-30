/**
 * 页面加载后读取规范导航和正文，添加横向滚动按钮，按条号分组并折叠旧版对照，输出带返回和定位功能的阅读页面。
 */

(function() {
    'use strict';

    /** 为超出可见宽度的规范导航添加左右按钮，保留原生滚轮和触控滚动。 */
    function initBookNavigation() {
        const list = document.querySelector('.md-tabs__list');
        if (!list) return;
        const bar = list.parentElement;
        bar.classList.add('book-tabs');

        /** 创建翻页按钮。direction 为滚动方向，-1 向左，1 向右。 */
        function createArrow(direction) {
            const button = document.createElement('button');
            button.type = 'button';
            button.className = 'book-tabs-arrow';
            button.title = direction < 0 ? '向左滚动规范列表' : '向右滚动规范列表';
            button.setAttribute('aria-label', button.title);
            // 每次保留一部分当前标签，方便连续查找。
            button.addEventListener('click', () => {
                list.scrollBy({
                    left: direction * list.clientWidth * 0.8,
                    behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
                });
            });
            return button;
        }

        const left = createArrow(-1);
        const right = createArrow(1);
        list.before(left);
        list.after(right);

        /** 同步按钮状态，兼容缩放造成的亚像素偏差。 */
        function updateArrows() {
            left.disabled = list.scrollLeft <= 1;
            right.disabled = list.scrollLeft + list.clientWidth >= list.scrollWidth - 1;
        }

        /** 根据整栏宽度判断是否需要按钮，并让当前规范在首次显示时可见。 */
        function layout() {
            const overflow = list.scrollWidth > bar.clientWidth;
            left.hidden = right.hidden = !overflow;
            const active = list.querySelector('.md-tabs__item--active');
            if (overflow && active) {
                const item = active.getBoundingClientRect();
                const view = list.getBoundingClientRect();
                if (item.left < view.left || item.right > view.right) {
                    list.scrollLeft += item.left - view.left - (view.width - item.width) / 2;
                }
            }
            updateArrows();
        }

        list.addEventListener('scroll', updateArrows, { passive: true });
        new ResizeObserver(layout).observe(bar);
        document.fonts.ready.then(layout);
    }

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

    /** 经图表或公式链接进入折叠区时，展开目标所在的对照内容。 */
    function revealReference() {
        const target = document.getElementById(location.hash.slice(1));
        const container = target?.closest('details');
        if (container && !container.open) {
            container.open = true;
            target.scrollIntoView();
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
        initBookNavigation();
        groupClauseContent();
        revealReference();
        window.addEventListener('hashchange', revealReference);
        initBackButton();
    });

})();
