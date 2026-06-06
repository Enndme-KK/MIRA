<template>
  <footer class="footer">
    <div class="footer-container">
      <!-- 修改这里：把图标+文字换成图片 -->
      <div class="footer-logo">
        <!-- 原来的图标和文字被注释掉了，下面是新的图片logo -->
        <!-- <i class="fas fa-cube"></i>
        <span>MIRA</span> -->
        <img src="@/assets/images/footer-logo.png" alt="MIRA" class="footer-logo-img">
      </div>
      <div class="footer-copyright">© 2026 MIRA. 用每一次AI对话，兑换一张真实Offer。</div>
      <div class="footer-beian">
        <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">蜀ICP备2026020279号</a>
        <a href="http://www.beian.gov.cn/portal/registerSystemInfo?recordcode=51032202000230" target="_blank" rel="noopener noreferrer">
          川公网安备51032202000230号
        </a>
      </div>
    </div>
  </footer>
</template>

<style lang="scss" scoped>
@use '@/styles/home.scss' as *;

.footer-logo {
  .footer-logo-img {
    height: 60px;
    width: auto;
    object-fit: contain;
    margin-left: 80px;
  }
}

.footer-beian {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  flex-wrap: wrap;

  a {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    text-decoration: none;

  }
}
</style>
