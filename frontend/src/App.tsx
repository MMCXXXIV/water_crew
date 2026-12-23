import type { User } from "./types.ts";
import { STORAGE_KEY } from "./api.ts";
import { useState } from "react";
import Login from "./components/Login.tsx";

function validateParseUser(user: unknown): user is User {
  if (typeof user !== "object" || user === null) {
    return false;
  }

  const data = user as Record<string, unknown>;

  return (
    typeof data.id === "number" &&
    typeof data.full_name === "string" &&
    data.full_name.trim() !== "" &&
    (data.role === "ADMIN" || data.role === "WORKER")
  );
}

function loadUser(): User | null {
  const raw = localStorage.getItem(STORAGE_KEY);

  if (!raw) return null;

  try {
    const parsed: unknown = JSON.parse(raw);

    if (!validateParseUser(parsed)) {
      localStorage.removeItem(STORAGE_KEY);
      return null;
    }
    return parsed;
  } catch {
    localStorage.removeItem(STORAGE_KEY);
    return null;
  }
}

const App = () => {
  const [user, setUser] = useState<User | null>(loadUser);

  function handleSignOut() {
    localStorage.removeItem(STORAGE_KEY);
    setUser(null);
  }

  if (user === null) {
    return <Login onLogin={setUser} />;
  }

  return (
    <>
      <h1>Welcome {user.full_name}</h1>
      <button onClick={handleSignOut}>Sign Out</button>
    </>
  );
};

export default App;
