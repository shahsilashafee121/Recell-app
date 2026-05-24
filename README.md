📱 Recell — Refurbished Mobile Marketplace

A modern web application to buy and sell refurbished mobile phones safely, affordably, and transparently.

![GitHub repo size](https://img.shields.io/github/repo-size/shahsilashafee121/recell?style=for-the-badge)
![GitHub stars](https://img.shields.io/github/stars/shahsilashafee121/recell?style=for-the-badge)
![GitHub forks](https://img.shields.io/github/forks/shahsilashafee121/recell?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## 📸 Demo




<img width="510" height="1000" alt="image" src="https://github.com/user-attachments/assets/84451452-469b-4542-98d4-824b08d19d1e" />

---

## 💡 About

**Recell** is a platform that connects buyers and sellers of refurbished mobile phones. Every device is listed with a detailed condition report, grade, and verified seller information — making second-hand phone buying simple, safe, and trustworthy.

---

## ✨ Features

- 📦 **Product Listings** — Browse refurbished phones with photos, specs, and condition grade
- 🔍 **Search & Filter** — Filter by brand, price, condition, and storage
- 🛒 **Shopping Cart** — Add phones and checkout seamlessly
- 👤 **User Authentication** — Secure signup/login for buyers and sellers
- 🏷️ **Condition Grading** — Phones graded as Like New / Good / Fair
- 💬 **Seller Profiles** — View seller ratings and reviews
- ❤️ **Wishlist** — Save favourite devices for later
- 📦 **Order Tracking** — Track your order status in real time
- 🔐 **Admin Panel** — Manage listings, users, and orders
- 💳 **Secure Payments** — Safe and encrypted checkout

---

## 🛠️ Built With

![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Angular](https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=node.js&logoColor=white)

![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38BDF8?style=for-the-badge&logo=tailwindcss&logoColor=white)

---

## 📁 Project Structure

```
recell/
├── client/                   # React frontend
│   ├── src/
│   │   ├── components/       # Reusable UI components
│   │   ├── pages/            # Page components
│   │   │   ├── Home.jsx
│   │   │   ├── Listings.jsx
│   │   │   ├── ProductDetail.jsx
│   │   │   ├── Cart.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── context/          # Global state
│   │   └── App.js
├── server/                   # Express backend
│   ├── models/               # MongoDB models
│   │   ├── User.js
│   │   ├── Product.js
│   │   └── Order.js
│   ├── routes/               # API routes
│   ├── controllers/          # Business logic
│   ├── middleware/           # Auth middleware
│   └── server.js
├── .env.example
├── package.json
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/shahsilashafee121/recell.git
cd recell
```

### 2. Install dependencies
```bash
# Install server dependencies
cd server
npm install

# Install client dependencies
cd ../client
npm install
```

### 3. Configure environment variables
```bash
cp .env.example .env
```


### 4. Run the application
```bash
# Run backend
cd server
npm run dev

# Run frontend (new terminal)
cd client
npm start
```

### 5. Open in browser
```
http://localhost:3000
```

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login user |
| GET | `/api/products` | Get all listings |
| POST | `/api/products` | Create new listing |
| GET | `/api/products/:id` | Get single product |
| PUT | `/api/products/:id` | Update listing |
| DELETE | `/api/products/:id` | Delete listing |
| POST | `/api/orders` | Place an order |
| GET | `/api/orders/:id` | Get order details |

---

## 📱 Phone Condition Grades

| Grade | Condition | Description |
|-------|-----------|-------------|
| 🟢 A | Like New | Minimal to no signs of use |
| 🟡 B | Good | Minor scratches, fully functional |
| 🟠 C | Fair | Visible wear, works perfectly |

---

## 👤 Default Login

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@recell.com | admin123 |
| Buyer | buyer@recell.com | buyer123 |

> ⚠️ Change these credentials after first login!

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 📫 Contact

**Shahsila Shafeer**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shahsila-shafeer-960b07326)
[![Gmail](https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:yourname@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shahsilashafee121)

---

⭐ *If you found this project helpful, please give it a star!*
