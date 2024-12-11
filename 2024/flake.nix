{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";

  outputs = inputs: {
    devShells = builtins.mapAttrs (system: pkgs: {
      default = pkgs.mkShell {
        packages = with pkgs; [
          scala
          sbt
          scalafmt
          scalafix
          scala-cli
          metals
          nixfmt-rfc-style
        ];
      };
    }) inputs.nixpkgs.legacyPackages;
  };
}
