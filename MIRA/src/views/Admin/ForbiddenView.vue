<template>
  <div class="forbidden-page">
    <h1 class="forbidden-title">无权访问监管控制台</h1>
    <p class="forbidden-desc">
      当前账号不是管理员。若需开通，请在数据库中将对应用户的
      <code class="forbidden-code">is_admin</code>
      设为 1。
    </p>
    <router-link class="forbidden-btn" to="/">返回首页</router-link>
  </div>
</template>

<style scoped>
.forbidden-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
  font-family: Inter, system-ui, sans-serif;
  background: #f7f9fb;
  color: #191c1e;
}
.forbidden-title {
  margin: 0 0 0.5rem;
  font-size: 1.5rem;
  font-weight: 700;
  color: #00342b;
}
.forbidden-desc {
  margin: 0 0 2rem;
  max-width: 28rem;
  text-align: center;
  line-height: 1.6;
  color: #3f4945;
  font-size: 0.9375rem;
}
.forbidden-code {
  font-size: 0.85em;
  color: #191c1e;
}
.forbidden-btn {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  border-radius: 0.25rem;
  background: #004d40;
  color: #fff;
  font-size: 0.875rem;
  font-weight: 500;
  text-decoration: none;
}
.forbidden-btn:hover {
  opacity: 0.92;
}
</style>
