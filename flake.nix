{
  description = "My Python Flake Shells";

  inputs = { nixpkgs.url = "nixpkgs/nixos-22.11"; };

  outputs = { self, nixpkgs, ... }@inputs:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in {
      devShells.x86_64-linux.default = pkgs.mkShell {
        nativeBuildInputs = let
          devpython = pkgs.python3.withPackages (ps: with ps; [ virtualenv pip setuptools wheel ]);
        in [ devpython ];

        shellHook = ''
          # Activate virtual environment if it exists
          if [ -d ./.venv ]; then
            source ./.venv/bin/activate
          fi
        '';
      };
    };
}
