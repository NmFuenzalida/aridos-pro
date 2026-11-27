# Sistema de Diseño - Áridos Pro

Guía completa de estilos y componentes reutilizables para el proyecto Áridos Pro.

---

## 🎨 Paleta de Colores

```js
colors: {
    "primary": "#f5576c",        // Rojo principal (alertas, CTAs)
    "secondary": "#667eea",      // Púrpura secundario (acentos)
    "background-light": "#fafafa",
    "background-dark": "#0f172a",
    "slate-custom": "#334155",
}
```

### Estados de Alertas
- **Normal**: `text-emerald-600` / `bg-emerald-500`
- **Advertencia**: `text-amber-600` / `bg-amber-500`
- **Crítico**: `text-red-600` / `bg-red-500`

---

## 🔧 Configuración Base

### Tailwind Config
```html
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<script id="tailwind-config">
    tailwind.config = {
        darkMode: "class",
        theme: {
            extend: {
                colors: {
                    "primary": "#f5576c",
                    "secondary": "#667eea",
                    "background-light": "#fafafa",
                    "background-dark": "#0f172a",
                    "slate-custom": "#334155",
                },
                fontFamily: {
                    "display": ["Inter", "sans-serif"]
                },
            },
        },
    }
</script>
```

### Fuentes e Íconos
```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/icon?family=Material+Icons+Outlined" rel="stylesheet"/>
```

### Estilos Globales
```css
body {
    font-family: 'Inter', sans-serif;
    -webkit-font-smoothing: antialiased;
}

.glass-header {
    background: rgba(250, 250, 250, 0.8);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid rgba(245, 87, 108, 0.1);
}

.technical-grid {
    background-image: radial-gradient(circle, #e5e7eb 1px, transparent 1px);
    background-size: 24px 24px;
}
```

---

## 📦 Componentes Reutilizables

### 1. Header Fijo con Glassmorphism

```html
<header class="fixed top-0 w-full z-50 glass-header dark:bg-background-dark/80 dark:border-slate-800">
    <div class="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between">
        <div class="flex items-center gap-2">
            <div class="w-8 h-8 bg-gradient-to-br from-primary to-secondary rounded flex items-center justify-center text-white">
                <span class="material-icons-outlined text-xl">ICON_NAME</span>
            </div>
            <span class="font-bold text-lg tracking-tight text-slate-900 dark:text-white">TÍTULO</span>
        </div>
        <button class="bg-primary text-white px-4 py-2 rounded font-medium text-sm hover:bg-primary/90 transition-colors">
            Acción
        </button>
    </div>
</header>
```

### 2. Badge con Pulso (Alerta en Vivo)

```html
<div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-primary/10 text-primary text-xs font-semibold uppercase">
    <span class="relative flex h-2 w-2">
        <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-primary opacity-75"></span>
        <span class="relative inline-flex rounded-full h-2 w-2 bg-primary"></span>
    </span>
    Texto del Badge
</div>
```

### 3. Stat Card (Métrica)

```html
<div class="p-4 bg-slate-50 dark:bg-slate-800/50 rounded-lg border border-slate-100 dark:border-slate-700">
    <span class="text-[10px] text-slate-500 font-bold uppercase tracking-wider">
        Label Superior
    </span>
    <div class="text-2xl font-bold mt-1">142</div>
    <div class="text-[10px] text-emerald-500 font-medium mt-1">
        ↑ 12% vs ayer
    </div>
</div>
```

### 4. Card Mockup/Dashboard (Ventana con Controles)

```html
<div class="bg-white dark:bg-slate-900 rounded-xl border border-slate-200 dark:border-slate-800 shadow-2xl overflow-hidden">
    <!-- Window Controls -->
    <div class="bg-slate-50 dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700 px-4 py-2 flex items-center justify-between">
        <div class="flex gap-1.5">
            <div class="w-2.5 h-2.5 rounded-full bg-red-400"></div>
            <div class="w-2.5 h-2.5 rounded-full bg-amber-400"></div>
            <div class="w-2.5 h-2.5 rounded-full bg-emerald-400"></div>
        </div>
        <div class="flex items-center gap-2 text-[10px] font-mono text-slate-400">
            <span class="material-icons-outlined text-[12px] text-emerald-500">check_circle</span>
            STATUS TEXT
        </div>
    </div>

    <!-- Content -->
    <div class="p-4">
        <!-- Tu contenido aquí -->
    </div>
</div>
```

### 5. Panel de Alertas (Combustible)

```html
<div class="p-4 bg-gradient-to-br from-primary/5 to-secondary/5 rounded-lg border border-primary/20">
    <div class="flex items-center justify-between mb-2">
        <span class="text-xs font-bold text-slate-900 dark:text-white">
            Alertas de Combustible
        </span>
        <span class="px-2 py-0.5 bg-primary/20 text-primary text-[10px] font-bold rounded">
            ACTIVO
        </span>
    </div>
    <div class="grid grid-cols-3 gap-2 text-center">
        <div>
            <div class="text-xl font-bold text-emerald-600">12</div>
            <div class="text-[9px] text-slate-500 uppercase">Normal</div>
        </div>
        <div>
            <div class="text-xl font-bold text-amber-600">3</div>
            <div class="text-[9px] text-slate-500 uppercase">Advertencia</div>
        </div>
        <div>
            <div class="text-xl font-bold text-red-600">1</div>
            <div class="text-[9px] text-slate-500 uppercase">Crítico</div>
        </div>
    </div>
</div>
```

### 6. Activity Feed Item

```html
<div class="flex items-start gap-3">
    <div class="w-1.5 h-1.5 rounded-full bg-red-500 mt-1.5"></div>
    <div>
        <p class="text-[11px] font-semibold">🚨 Título del Evento</p>
        <p class="text-[10px] text-slate-400">Detalles • Más info</p>
    </div>
</div>
```

### 7. Timeline Vertical (Proceso)

```html
<div class="relative space-y-8">
    <!-- Línea vertical -->
    <div class="absolute left-4 top-0 bottom-0 w-px bg-slate-800"></div>

    <!-- Item -->
    <div class="relative flex gap-6 items-start">
        <div class="w-8 h-8 rounded-full bg-primary flex items-center justify-center z-10">
            <span class="material-icons-outlined text-sm">ICON</span>
        </div>
        <div>
            <h3 class="text-sm font-bold text-white uppercase tracking-widest mb-1">
                Título del Paso
            </h3>
            <p class="text-xs text-slate-400 mb-2">Descripción del paso</p>
            <span class="inline-block px-2 py-0.5 bg-slate-800 rounded text-[10px] font-mono text-primary border border-primary/20">
                BADGE TÉCNICO
            </span>
        </div>
    </div>
</div>
```

### 8. Module Card (Grid de Features)

```html
<div class="p-6 bg-white dark:bg-slate-900 rounded-xl border border-slate-100 dark:border-slate-800 hover:border-primary/30 transition-all group">
    <div class="w-10 h-10 rounded bg-slate-50 dark:bg-slate-800 flex items-center justify-center mb-4 group-hover:bg-primary/10 transition-colors">
        <span class="material-icons-outlined text-primary">ICON</span>
    </div>
    <h3 class="text-base font-bold mb-2">Título del Módulo</h3>
    <p class="text-xs text-slate-500 leading-relaxed">
        Descripción breve del módulo y sus capacidades.
    </p>
</div>
```

### 9. Section Header (Centrado)

```html
<div class="text-center mb-16">
    <h2 class="text-3xl font-bold text-slate-900 dark:text-white mb-4 tracking-tight">
        Título de Sección
    </h2>
    <p class="text-slate-500 max-w-xl mx-auto text-sm">
        Descripción introductoria de la sección.
    </p>
</div>
```

### 10. Tech Stack Box (Frontend/Backend)

```html
<!-- Frontend -->
<div class="w-full max-w-sm p-4 bg-white border border-slate-300 rounded-lg shadow-sm">
    <div class="text-[10px] font-mono text-slate-400 mb-2">FRONTEND_LAYER</div>
    <div class="flex justify-between items-center px-4 py-2 bg-slate-50 rounded">
        <span class="text-xs font-bold">REACT + VITE</span>
        <span class="text-[10px] bg-secondary/20 text-secondary px-1.5 rounded">PWA</span>
    </div>
</div>

<!-- Backend -->
<div class="w-full max-w-sm p-4 bg-slate-900 text-white rounded-lg shadow-xl">
    <div class="text-[10px] font-mono text-slate-500 mb-2">BACKEND_LAYER</div>
    <div class="space-y-2">
        <div class="flex justify-between items-center px-4 py-2 bg-slate-800 rounded">
            <span class="text-xs font-bold text-white">FASTAPI + PYTHON</span>
        </div>
        <div class="flex justify-between items-center px-4 py-2 bg-slate-800 rounded">
            <span class="text-xs font-bold text-white">POSTGRESQL 16</span>
            <span class="text-[10px] bg-emerald-500/20 text-emerald-400 px-1.5 rounded">MULTI-TENANT</span>
        </div>
    </div>
</div>
```

### 11. FAQ Item (Acordeón)

```html
<div class="border-b border-slate-200 dark:border-slate-800 pb-4">
    <h4 class="text-sm font-bold flex justify-between items-center cursor-pointer">
        ¿Pregunta frecuente?
        <span class="material-icons-outlined text-slate-400">expand_more</span>
    </h4>
    <p class="text-xs text-slate-500 mt-2 leading-relaxed">
        Respuesta detallada a la pregunta con toda la información necesaria.
    </p>
</div>
```

---

## 🎯 Botones

### Primario
```html
<button class="bg-primary text-white px-8 py-4 rounded font-semibold text-base shadow-lg shadow-primary/20 hover:bg-primary/90 transition">
    Acción Principal
</button>
```

### Secundario
```html
<button class="bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 px-8 py-4 rounded font-semibold text-base hover:bg-slate-50 transition">
    Acción Secundaria
</button>
```

### Small
```html
<button class="bg-primary text-white px-4 py-2 rounded font-medium text-sm hover:bg-primary/90 transition-colors">
    Acción
</button>
```

---

## 📐 Layout y Espaciado

### Contenedor Principal
```html
<main class="pt-16"> <!-- pt-16 compensa el header fijo -->
    <section class="px-6 py-16 md:py-24 max-w-4xl mx-auto">
        <!-- Contenido -->
    </section>
</main>
```

### Grid Responsive (Módulos)
```html
<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <!-- Cards -->
</div>
```

### Grid Stats (2 columnas)
```html
<div class="grid grid-cols-2 gap-4">
    <!-- Stat cards -->
</div>
```

### Grid Dashboard (2/3 + 1/3)
```html
<div class="grid grid-cols-1 md:grid-cols-3 gap-4">
    <div class="md:col-span-2">
        <!-- Contenido principal -->
    </div>
    <div>
        <!-- Sidebar -->
    </div>
</div>
```

---

## 🌙 Dark Mode

Todos los componentes soportan dark mode con el patrón:
- `bg-white dark:bg-slate-900`
- `text-slate-900 dark:text-white`
- `border-slate-200 dark:border-slate-800`

---

## 🔤 Tipografía

### Tamaños Comunes
- **Hero**: `text-4xl md:text-6xl font-extrabold`
- **Section Title**: `text-3xl font-bold`
- **Card Title**: `text-base font-bold`
- **Label**: `text-[10px] font-bold uppercase tracking-wider`
- **Body Small**: `text-xs leading-relaxed`

---

## 🎭 Íconos Material

Usa `material-icons-outlined` para consistencia:
- Camión: `local_shipping`
- Alerta: `notifications_active`, `warning`
- Check: `check_circle`
- Combustible: `local_gas_station`
- Despacho: `send`
- Analítica: `analytics`
- Clientes: `business`

---

## 💡 Buenas Prácticas

1. **Consistencia**: Usa siempre los mismos estilos para elementos similares
2. **Espaciado**: Respeta `gap-4`, `gap-6`, `mb-4`, `mb-6` para coherencia
3. **Hover States**: Agrega `transition-all group` para interactividad
4. **Bordes**: Usa `border-slate-100 dark:border-slate-700` consistentemente
5. **Sombras**: `shadow-lg shadow-primary/20` para elementos destacados
6. **Redondeos**: `rounded` (4px), `rounded-lg` (8px), `rounded-xl` (12px)

---

## 📱 Responsive

- Desktop: `md:` (768px+)
- Mobile first: sin prefijo
- Flex responsive: `flex-col sm:flex-row`
- Grid responsive: `grid-cols-1 md:grid-cols-3`

---

## 🚀 Ejemplo Completo de Vista

```html
<!DOCTYPE html>
<html class="light" lang="es">
<head>
    <!-- Copiar HEAD del index.html -->
</head>
<body class="bg-background-light dark:bg-background-dark text-slate-custom dark:text-gray-300 font-display">

<!-- Header -->
<!-- Copiar header del index.html -->

<main class="pt-16">
    <section class="px-6 py-16 max-w-6xl mx-auto">
        <h1 class="text-3xl font-bold text-slate-900 dark:text-white mb-8">
            Mi Vista
        </h1>

        <!-- Grid de contenido -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <!-- Usar componentes de arriba -->
        </div>
    </section>
</main>

</body>
</html>
```

---

**¡Listo!** Con este sistema de diseño puedes crear cualquier vista manteniendo el estilo profesional y consistente de Áridos Pro. 🎨✨
