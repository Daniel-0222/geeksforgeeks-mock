### 描述

页脚中"Company"部分的所有链接（About Us、Careers、Privacy Policy、Contact Us）以及"Connect"部分的社交媒体链接（YouTube、LinkedIn、Twitter、GitHub）都指向 "#"，点击后没有任何导航。

### 复现步骤

1. 打开应用任意页面
2. 滚动到页面底部的 footer 区域
3. 点击 "About Us"、"Careers" 或任何社交媒体链接

### 期望行为

点击这些链接后应该导航到对应的页面，例如 About Us 页面应显示公司信息，社交媒体链接应该打开对应的社交媒体平台页面。

### 实际行为

所有这些链接的 href 都是 "#"，点击后页面只是跳转到顶部，没有任何实际的导航或内容展示。
