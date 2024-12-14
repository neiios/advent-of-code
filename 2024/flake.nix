{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs = inputs: {
    devShells = builtins.mapAttrs (system: pkgs: {
      default = pkgs.mkShell {
        packages = with pkgs; [
          scala
          scala-cli
          scalafmt
          scalafix
          metals
          nixfmt-rfc-style
        ];
      };
    }) inputs.nixpkgs.legacyPackages;
  };
}
