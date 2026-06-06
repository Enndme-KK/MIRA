import { login, register } from '@/api/auth.js'

export const registerUser = async ({ nickname, email, password }) => {
  const res = await register({
    nickname,
    email,
    password
  })
  return {
    token: res.token,
    user: res.user
  }
}

export const loginUser = async ({ email, password }) => {
  const res = await login({
    email,
    password
  })
  return {
    token: res.token,
    user: res.user
  }
}

