import { useState, type SubmitEvent } from "react";
import type { User } from "../types.ts";
import { apiRequest, STORAGE_KEY } from "../api.ts";

type LoginProps = {
  onLogin: (user: User) => void;
};

const Login = ({ onLogin }: LoginProps) => {
  const [password, setPassword] = useState<string>("");
  const [fullName, setFullName] = useState<string>("");
  const [error, setError] = useState<string | null>(null);

  async function onSubmit(e: SubmitEvent) {
    e.preventDefault();
    setError(null);

    const normalizedName = fullName.trim();

    if (normalizedName === "") {
      setError("Name cant be empty");
      return;
    }

    const options = {
      method: "POST",
      body: JSON.stringify({ full_name: normalizedName, password }),
    };

    try {
      const user = await apiRequest<User>("login", options);

      localStorage.setItem(STORAGE_KEY, JSON.stringify(user));

      onLogin(user);
    } catch (err) {
      if (err instanceof Error) {
        setError(err.message);
      } else {
        setError("Some error occurred");
      }
    }
  }

  return (
    <form onSubmit={onSubmit}>
      <label htmlFor="fullName">Full Name:</label>
      <input
        value={fullName}
        type="text"
        id="fullName"
        onChange={(e) => setFullName(e.target.value)}
        required
      />

      <label htmlFor="password">Password:</label>
      <input
        value={password}
        type="password"
        id="password"
        onChange={(e) => setPassword(e.target.value)}
        required
      />

      <button type="submit">Submit</button>

      {error && <p>{error}</p>}
    </form>
  );
};

export default Login;
