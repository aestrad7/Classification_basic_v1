{
  description = "Classification_basic_v1";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";
  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
      # seaborn/narwhals sin tests: evita compilar polars y deps de test desde fuente
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = with pkgs; [
          ((python312.override { packageOverrides = _: super: { seaborn = super.seaborn.overridePythonAttrs (_: { doCheck = false; }); narwhals = super.narwhals.overridePythonAttrs (_: { doCheck = false; }); pybreaker = super.pybreaker.overridePythonAttrs (_: { doCheck = false; }); }; }).withPackages (ps: with ps; [
            numpy pandas matplotlib seaborn scikit-learn
            jupyterlab nbconvert nbformat ipykernel
          ]))
          uv poetry git
        ];
        shellHook = ''
          export LD_LIBRARY_PATH=${pkgs.stdenv.cc.cc.lib}/lib:$LD_LIBRARY_PATH
          export POETRY_VIRTUALENVS_IN_PROJECT=1
          export UV_PYTHON_DOWNLOADS=never UV_PYTHON=python3.12
        '';
      };
    };
}
