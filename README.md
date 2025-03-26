Voici le **README** sans emoji, tout en conservant la clarté et la structure optimale pour ton projet.

---

# **AI Backend with FastAPI, LangChain & Hugging Face**

## **Description**
Ce projet est un backend basé sur **FastAPI**, intégrant **LangChain**, **Hugging Face** et **OpenAI** pour la gestion de modèles d'intelligence artificielle. Il utilise **Supabase** comme base de données et est entièrement conteneurisé avec **Docker**.

---

## **Structure du projet**
```
backend/
│── app/
│   ├── api/               # Endpoints API
│   │   ├── endpoints/     # Routes spécifiques (chat, upload, etc.)
│   ├── core/              # Configuration et gestion des variables d'env
│   ├── models/            # Modèles de données (Base de données)
│   ├── services/          # Logique métier (IA, stockage, etc.)
│   ├── utils/             # Fonctions utilitaires
│   ├── main.py            # Point d'entrée FastAPI
│── .env                   # Variables d'environnement (non inclus dans Git)
│── Dockerfile             # Configuration pour Docker
│── docker-compose.yml     # Orchestration des services
│── requirements.txt       # Dépendances Python
│── README.md              # Documentation du projet
```

---

## **Installation et exécution**

### **1. Cloner le projet**
```bash
git clone https://github.com/ton-repo/backend-ai.git
cd backend-ai
```

### **2. Créer un environnement virtuel**
```bash
python -m venv .venv
source .venv/bin/activate  # Sur Mac/Linux
venv\Scripts\activate      # Sur Windows
```

### **3. Installer les dépendances**
```bash
pip install -r requirements.txt
```

### **4. Configurer les variables d’environnement**
Créer un fichier **`.env`** à la racine et ajouter les clés suivantes :
```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
HF_API_KEY=your_huggingface_key
OPENAI_API_KEY=your_openai_key
```

### **5. Lancer le projet**
```bash
uvicorn app.main:app --reload
```
L'API sera accessible sur **`http://127.0.0.1:8000`**.

---

## **Utilisation avec Docker**
### **1. Construire et exécuter les conteneurs**
```bash
docker-compose up --build -d
```

### **2. Vérifier les logs**
```bash
docker-compose logs -f
```

### **3. Arrêter les conteneurs**
```bash
docker-compose down
```

---

## **Endpoints principaux**
| Méthode | Endpoint          | Description                      |
|---------|------------------|----------------------------------|
| `GET`   | `/`              | Vérifier le statut du serveur   |
| `POST`  | `/api/chat`      | Envoyer un message au chatbot   |
| `POST`  | `/api/upload`    | Envoyer une image à analyser    |

**Documentation Swagger disponible sur :**  
`http://127.0.0.1:8000/docs`

---

## **Technologies utilisées**
| **Technologie**  | **Utilisation** |
|-----------------|----------------|
| **FastAPI**      | Framework backend ultra-rapide |
| **LangChain**    | Gestion des modèles d'IA |
| **Hugging Face** | API de modèles pré-entraînés |
| **OpenAI**       | GPT pour certaines fonctionnalités |
| **Supabase**     | Base de données PostgreSQL |
| **Docker**       | Conteneurisation du projet |

---

## **Évolutions futures**
- Amélioration des modèles d'IA
- Intégration de **n8n** pour l'automatisation
- Ajout d'un système d'authentification sécurisée
- Documentation détaillée avec **OpenAPI**

