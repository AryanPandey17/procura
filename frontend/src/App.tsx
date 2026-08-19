import { useEffect } from "react";
import { useApp } from "./hooks/useApp";
import { AppRoutes } from "./routes/AppRoutes";

export function App() {
  const { initialize } = useApp();

  useEffect(() => {
    void initialize();
  }, [initialize]);

  return <AppRoutes />;
}
