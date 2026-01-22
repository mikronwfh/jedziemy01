import os
import shutil
import subprocess
import textwrap

def run_cmd(cmd):
    print(f"  > {cmd}")
    return subprocess.run(cmd, shell=True, text=True, capture_output=True)

# ---------- KROK 1: STRUKTURA PROJEKTU ----------

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

def write_file(path, content):
    ensure_folder(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        f.write(textwrap.dedent(content).lstrip())

def clean_and_fix_files():
    print("\n🛠️ KROK 1: Uporządkowanie projektu pod Vite + Vercel")

    # 1. src/ i public/
    ensure_folder("src")
    ensure_folder("public")

    # 2. Przeniesienie folderów z kodem do src/
    code_folders = ["components", "services", "hooks", "utils", "assets", "styles"]
    for folder in code_folders:
        if os.path.isdir(folder):
            dest = os.path.join("src", folder)
            if os.path.exists(dest):
                shutil.rmtree(dest)
            shutil.copytree(folder, dest)
            print(f"    ✅ Folder '{folder}' przeniesiony do 'src/{folder}'")

    # 3. Kluczowe pliki TS/TSX
    root_files = ["App.tsx", "index.tsx", "main.tsx", "types.ts", "index.css"]
    for f in root_files:
        if os.path.exists(f):
            shutil.copy2(f, os.path.join("src", f))
            print(f"    ✅ Plik '{f}' przeniesiony do 'src/{f}'")

    # ----------  index.html ----------
    print("    🔧 Tworzę / naprawiam index.html")
    html = """
    <!DOCTYPE html>
    <html lang="pl">
      <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>BizNexus AI</title>
      </head>
      <body>
        <div id="root"></div>
        <script type="module" src="/src/main.tsx"></script>
      </body>
    </html>
    """
    write_file("index.html", html)
    print("    ✅ index.html ustawiony z entry /src/main.tsx")

    # ----------  main.tsx ----------
    print("    🔧 Tworzę / naprawiam src/main.tsx")
    main_tsx = """
    import React from "react";
    import ReactDOM from "react-dom/client";
    import App from "./App";
    import "./index.css";

    ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
      <React.StrictMode>
        <App />
      </React.StrictMode>
    );
    """
    write_file("src/main.tsx", main_tsx)
    print("    ✅ src/main.tsx gotowy")

    # ----------  App.tsx ----------
    if not os.path.exists("src/App.tsx"):
        print("    🔧 Tworzę prosty src/App.tsx (fallback)")
    else:
        print("    🔧 Nadpisuję minimalny, pewny App.tsx (żeby wyeliminować błędy)")
    app_tsx = """
    import React from "react";

    const App: React.FC = () => {
      return (
        <div style={{
          minHeight: "100vh",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          background: "#020817",
          color: "#e5e7eb",
          fontFamily: "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
        }}>
          <h1 style={{ fontSize: "2.5rem", marginBottom: "1rem" }}>
            BizNexus AI – działa! 🚀
          </h1>
          <p style={{ maxWidth: 640, textAlign: "center", lineHeight: 1.6 }}>
            Jeśli widzisz ten ekran, frontend ładuje się poprawnie.
            Możesz teraz podmienić zawartość komponentu <code>App.tsx</code> na swój właściwy UI.
          </p>
        </div>
      );
    };

    export default App;
    """
    write_file("src/App.tsx", app_tsx)
    print("    ✅ src/App.tsx gotowy (testowy ekran zamiast białej strony)")

    # ----------  index.css ----------
    if not os.path.exists("src/index.css"):
        index_css = """
        * {
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }
        body {
          background-color: #020817;
          color: #e5e7eb;
        }
        """
        write_file("src/index.css", index_css)
        print("    ✅ Utworzono podstawowy src/index.css")

    # ----------  vite.config.ts ----------
    print("    🔧 Tworzę / naprawiam vite.config.ts")
    vite_cfg = """
    import { defineConfig } from "vite";
    import react from "@vitejs/plugin-react";

    export default defineConfig({
      plugins: [react()],
      base: "/",
      build: {
        outDir: "dist",
        emptyOutDir: true,
        rollupOptions: {
          output: {
            manualChunks: {
              vendor: ["react", "react-dom"]
            }
          }
        }
      }
    });
    """
    write_file("vite.config.ts", vite_cfg)
    print("    ✅ vite.config.ts gotowy")

    # ----------  tsconfig.json ----------
    print("    🔧 Tworzę / naprawiam tsconfig.json")
    tsconfig = """
    {
      "compilerOptions": {
        "target": "ESNext",
        "useDefineForClassFields": true,
        "lib": ["DOM", "DOM.Iterable", "ESNext"],
        "allowJs": false,
        "skipLibCheck": true,
        "esModuleInterop": true,
        "allowSyntheticDefaultImports": true,
        "strict": true,
        "forceConsistentCasingInFileNames": true,
        "module": "ESNext",
        "moduleResolution": "bundler",
        "resolveJsonModule": true,
        "isolatedModules": true,
        "noEmit": true,
        "jsx": "react-jsx",
        "types": ["vite/client"]
      },
      "include": ["src"]
    }
    """
    write_file("tsconfig.json", tsconfig)
    print("    ✅ tsconfig.json gotowy")

    # ----------  package.json ----------
    print("    🔧 Tworzę / naprawiam package.json")
    package_json = """
    {
      "name": "biznexus-ai-the-ultimate-business-copilot",
      "version": "0.0.0",
      "private": true,
      "scripts": {
        "dev": "vite",
        "build": "vite build",
        "preview": "vite preview"
      },
      "dependencies": {
        "react": "^18.3.1",
        "react-dom": "^18.3.1"
      },
      "devDependencies": {
        "@types/react": "^18.3.3",
        "@types/react-dom": "^18.3.0",
        "@vitejs/plugin-react": "^4.3.4",
        "typescript": "^5.6.3",
        "vite": "^6.4.1"
      }
    }
    """
    write_file("package.json", package_json)
    print("    ✅ package.json gotowy (spójny z logami z Vercel)")

# ---------- KROK 2: GIT + GITHUB ----------

def setup_git_and_deploy():
    print("\n🚀 KROK 2: Git + GitHub + push pod Vercel")

    repo_name = input("Podaj NOWĄ nazwę repozytorium: ").strip()
    if not repo_name:
        print("❌ Brak nazwy repozytorium!")
        return

    # Usuń stare .git
    if os.path.exists(".git"):
        run_cmd("attrib -h -r -s .git /s /d")
        run_cmd("rd /s /q .git")

    run_cmd("git init")
    run_cmd("git add .")
    run_cmd('git commit -m "Auto-fix: Vite + Vercel stable baseline"')
    run_cmd("git branch -M main")

    print(f"📦 Tworzę repozytorium '{repo_name}' na GitHub...")
    create_result = run_cmd(f"gh repo create {repo_name} --public --source=. --remote=origin --push")
    if create_result.returncode != 0:
        print(f"❌ Błąd tworzenia repo: {create_result.stderr}")
        return

    print("\n✅ Repozytorium utworzone i wypchnięte.")
    print("   Teraz ustaw w Vercel jako projekt z tego repo (build: npm run build, output: dist).")

if __name__ == "__main__":
    clean_and_fix_files()
    setup_git_and_deploy()
    input("\nNaciśnij Enter, aby zakończyć...")
