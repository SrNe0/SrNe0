<p align="center"><b>Español</b> · <a href="https://github.com/SrNe0/SrNe0/blob/main/README.en.md">English</a></p>

<p align="center">
  <img src="header.svg" alt="¡Hola! Soy Diego · Desarrollador backend junior · APIs REST con Java, Python y TypeScript · Ingeniería de Sistemas, UIS · Docker, CI/CD y Linux">
</p>

---

## Sobre mí

- Me gusta construir **APIs REST** y verlas funcionando de principio a fin 
- En mi último trabajo mantuve APIs con **FastAPI** y **Nest.js**, procesé transacciones con colas de **AWS SQS** y encontré una falla de producción que venía de la configuración del pipeline de **CI/CD**
- Tengo mi propio servidor con **Arch Linux**, donde despliego mis proyectos con **Docker** y **CI/CD** <img src="tux.svg" height="18" alt="Linux"> 🐳
- Mi portafolio y mis demos están en vivo: [srne0.dev](https://srne0.dev) 🌐
- Complemento mi formación con **ciberseguridad** y estoy aprendiendo **C# / .NET** 🔐

## En qué ando ahora

### 📦 [inventory-backend](https://github.com/SrNe0/inventory-backend)

[![Última versión](https://img.shields.io/github/v/release/SrNe0/inventory-backend?style=flat-square&labelColor=1B1230&color=7F3FBF&label=versi%C3%B3n)](https://github.com/SrNe0/inventory-backend/releases/latest) [![Último commit](https://img.shields.io/github/last-commit/SrNe0/inventory-backend?style=flat-square&labelColor=1B1230&color=C0479F&label=%C3%BAltimo%20commit)](https://github.com/SrNe0/inventory-backend/commits/main)

API de inventario con Java 25 + Spring Boot 4.1: categorías, productos con SKU único y bloqueo optimista, y seguridad con JWT y roles. Mi prueba favorita lanza 8 hilos a crear la misma categoría y exige un `201` y siete `409`. Ahora voy por los movimientos de inventario: entradas, salidas y ajustes inmutables.

### 📅 [reservas-app](https://github.com/SrNe0/reservas-app)

[![Última versión](https://img.shields.io/github/v/release/SrNe0/reservas-app?style=flat-square&labelColor=1B1230&color=7F3FBF&label=versi%C3%B3n)](https://github.com/SrNe0/reservas-app/releases/latest) [![Último commit](https://img.shields.io/github/last-commit/SrNe0/reservas-app?style=flat-square&labelColor=1B1230&color=C0479F&label=%C3%BAltimo%20commit)](https://github.com/SrNe0/reservas-app/commits/main)

Reservas y turnos para negocios pequeños. Cero dobles reservas bajo concurrencia: 50 hilos piden el mismo turno y queda una sola reserva. Ya tiene roles, refresh tokens rotados y aislamiento entre negocios. Envía un correo de recordatorio 24 horas antes de la reserva, con la cola en Redis, y guarda en caché la consulta de disponibilidad.

### <img src="tux.svg" height="22" alt=""> [alcor-fix](https://github.com/SrNe0/alcor-fix)

[![Última versión](https://img.shields.io/github/v/release/SrNe0/alcor-fix?style=flat-square&labelColor=1B1230&color=7F3FBF&label=versi%C3%B3n)](https://github.com/SrNe0/alcor-fix/releases/latest) [![Último commit](https://img.shields.io/github/last-commit/SrNe0/alcor-fix?style=flat-square&labelColor=1B1230&color=C0479F&label=%C3%BAltimo%20commit)](https://github.com/SrNe0/alcor-fix/commits/main)

Arreglo del controlador del lector de tarjetas SD Alcor AU6625 en Linux, escrito en C. Es experimental y lo he probado en un solo portátil. Un primer parche, sobre el orden al retirar el controlador, [está en revisión en linux-mmc](https://lore.kernel.org/all/20261220031231.7594-1-diegosistemas29@gmail.com/).

## Qué busco

🔎 Un rol como **desarrollador backend junior** con Java/Spring Boot o Python. Remoto, híbrido o presencial: puedo trasladarme de ciudad.

## Tech Stack

**Backend y lenguajes**

![Python](https://img.shields.io/badge/PYTHON-3B2A66?style=for-the-badge&logo=python&logoColor=F28B3B)
![TypeScript](https://img.shields.io/badge/TYPESCRIPT-3B2A66?style=for-the-badge&logo=typescript&logoColor=F28B3B)
![Java](https://img.shields.io/badge/JAVA-3B2A66?style=for-the-badge&logo=openjdk&logoColor=F28B3B)
![FastAPI](https://img.shields.io/badge/FASTAPI-3B2A66?style=for-the-badge&logo=fastapi&logoColor=F28B3B)
![NestJS](https://img.shields.io/badge/NESTJS-3B2A66?style=for-the-badge&logo=nestjs&logoColor=F28B3B)
![Spring Boot](https://img.shields.io/badge/SPRING%20BOOT-3B2A66?style=for-the-badge&logo=springboot&logoColor=F28B3B)

**Frontend**

![React](https://img.shields.io/badge/REACT-3B2A66?style=for-the-badge&logo=react&logoColor=C0479F)
![Tailwind CSS](https://img.shields.io/badge/TAILWIND-3B2A66?style=for-the-badge&logo=tailwindcss&logoColor=C0479F)
![Vite](https://img.shields.io/badge/VITE-3B2A66?style=for-the-badge&logo=vite&logoColor=C0479F)

**Bases de datos**

![PostgreSQL](https://img.shields.io/badge/POSTGRESQL-3B2A66?style=for-the-badge&logo=postgresql&logoColor=B78AE8)
![MySQL](https://img.shields.io/badge/MYSQL-3B2A66?style=for-the-badge&logo=mysql&logoColor=B78AE8)
![MongoDB](https://img.shields.io/badge/MONGODB-3B2A66?style=for-the-badge&logo=mongodb&logoColor=B78AE8)
![SQLite](https://img.shields.io/badge/SQLITE-3B2A66?style=for-the-badge&logo=sqlite&logoColor=B78AE8)
![Redis](https://img.shields.io/badge/REDIS-3B2A66?style=for-the-badge&logo=redis&logoColor=B78AE8)

**DevOps y herramientas**

![Docker](https://img.shields.io/badge/DOCKER-3B2A66?style=for-the-badge&logo=docker&logoColor=F28B3B)
![GitHub Actions](https://img.shields.io/badge/GITHUB%20ACTIONS-3B2A66?style=for-the-badge&logo=githubactions&logoColor=F28B3B)
![Linux](https://img.shields.io/badge/LINUX-3B2A66?style=for-the-badge&logo=linux&logoColor=F28B3B)
![Git](https://img.shields.io/badge/GIT-3B2A66?style=for-the-badge&logo=git&logoColor=F28B3B)
![Cloudflare](https://img.shields.io/badge/CLOUDFLARE-3B2A66?style=for-the-badge&logo=cloudflare&logoColor=F28B3B)

## Contacto

[![Portafolio](https://img.shields.io/badge/PORTAFOLIO-srne0.dev-7F3FBF?style=for-the-badge&logo=googlechrome&logoColor=white)](https://srne0.dev)
[![LinkedIn](https://img.shields.io/badge/LINKEDIN-5E3A9E?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTIgMGgyMGEyIDIgMCAwIDEgMiAydjIwYTIgMiAwIDAgMS0yIDJIMmEyIDIgMCAwIDEtMi0yVjJhMiAyIDAgMCAxIDItMnptMS41IDl2MTEuNUg3Vjl6TTUuMjUgMy4zYTIuMSAyLjEgMCAxIDAgMCA0LjIgMi4xIDIuMSAwIDAgMCAwLTQuMnpNOS41IDl2MTEuNUgxM3YtNmMwLTEuNTAwLjctMi41MDAgMi0yLjUwMHMxLjgwMC45IDEuODAwIDIuNTAwdjZoMy43MDB2LTdjMC0zLTEuNjAwLTQuODAwLTQuMjAwLTQuODAwLTEuNjAwIDAtMi43MDAuOC0zLjMwMCAxLjgwMFY5eiIvPjwvc3ZnPg%3D%3D)](https://www.linkedin.com/in/diego-medina-srneo)
[![Correo](https://img.shields.io/badge/CORREO-C0479F?style=for-the-badge&logo=gmail&logoColor=white)](mailto:diegosistemas29@hotmail.com)
