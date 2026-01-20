const config = {
  plugins: {
    "@tailwindcss/postcss": {},
  },
  matcher: ['/', '/auth/login', '/auth/signup', '/dashboard/:path*', '/user'],
};


export default config;
