# RailMind AI — Plataforma Inteligente de Monitorización Ferroviaria

**RailMind AI** es un proyecto diseñado para mejorar la supervisión y el análisis de la información ferroviaria en España mediante el uso de tecnologías de inteligencia artificial.

El objetivo principal es desarrollar una plataforma capaz de centralizar información ferroviaria, detectar incidencias, analizar alertas y facilitar el acceso a la normativa del sector.

Actualmente, el sistema integra datos oficiales de Renfe mediante interfaces GTFS-Realtime, lo que permite consultar avisos relacionados con obras, interrupciones del servicio, retrasos y otras incidencias ferroviarias. Además, incorpora herramientas para clasificar automáticamente las alertas y evaluar su posible impacto operativo.

Uno de los componentes principales del proyecto es un sistema **RAG (Retrieval-Augmented Generation)**, que permite consultar documentación y normativa ferroviaria mediante búsquedas semánticas. De esta forma, los usuarios pueden localizar información relevante en los documentos y consultar las referencias correspondientes.

El proyecto también incluye un **AI Agent** capaz de identificar la intención de las consultas y ejecutar distintas funciones, como recuperar alertas ferroviarias, consultar cancelaciones y buscar información normativa.

A nivel técnico, RailMind AI utiliza Python y FastAPI para el backend, React para la interfaz web, ChromaDB como base de datos vectorial y Docker para la ejecución de los diferentes servicios. También incorpora un módulo de monitorización para consultar métricas como el número de solicitudes, la tasa de errores y el tiempo medio de respuesta.

La plataforma cuenta con un panel de control web que reúne información ferroviaria, análisis de alertas, consultas documentales y métricas del sistema en una misma interfaz.

**RailMind AI se encuentra actualmente en fase de prototipo funcional.** Su finalidad es servir como herramienta de consulta, monitorización y apoyo al análisis de información ferroviaria. No está diseñado para controlar trenes, gestionar señales ni sustituir los sistemas oficiales de seguridad y circulación ferroviaria.

En definitiva, el proyecto busca explorar cómo la inteligencia artificial, el análisis de datos y los sistemas de recuperación de información pueden contribuir a mejorar la gestión y la supervisión de la información ferroviaria.