{
  description = "Gacha game backend - FastAPI + SQLModel";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";  # Latest packages
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};

        pythonEnv = pkgs.python3.withPackages (ps: with ps; [
          fastapi
          uvicorn
          sqlmodel
          alembic
          psycopg2      # PostgreSQL driver
          python-dotenv # For .env files
          pyjwt
          passlib
          bcrypt
          pydantic
          email-validator
          pwdlib
          pytest
        ]);
      in
      {
        devShells.default = pkgs.mkShell {
          packages = [
            pythonEnv
            pkgs.postgresql  # For psql client and local server tools
            pkgs.docker-compose  
          ];

          shellHook = ''
            echo "Python dev shell ready"
            echo "FastAPI, SQLModel, Uvicorn, Alembic available globally"
            echo "Run: uvicorn main:app --reload"
            echo "PostgreSQL client: psql"
          '';
        };
      });
}
