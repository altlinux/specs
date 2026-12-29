%define _unpackaged_files_terminate_build 1

Name: sculta
Version: 0.6.0
Release: alt1

Summary: Lightweight Rust 3D modeling engine for AI agents (Blender alternative)
License: MIT
Group: Graphics
Url: https://github.com/wrong-nebula/sculta
VCS: https://github.com/wrong-nebula/sculta

# Source-url: https://github.com/wrong-nebula/%name/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: vendor-%version.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: cargo-vendor-checksum
BuildRequires: rust-cargo

%description
3D modeling for AI agents. Describe a part in a few lines of text and
get a checked 3D model, a preview image and a CAD file. No Blender and
no GPU needed.

%package -n sculta-mcp
Summary: Stdio MCP server for the Sculta 3D modeling engine
Group: Graphics

%description -n sculta-mcp
Starts a stdio JSON-RPC 2.0 MCP server so AI agents can build, check
and render 3D parts through Sculta.

%package -n sculta-server
Summary: Headless HTTP microservice for Sculta 3D synthesis
Group: Graphics

%description -n sculta-server
Zero-dependency multi-threaded HTTP microservice for Sculta 3D
synthesis and runtime asset processing.

%package -n sculta-cad
Summary: CAD plugin for Sculta: STEP/NURBS import, CNC DFM and ISO 286 tolerances
Group: Graphics

%description -n sculta-cad
Opt-in mechanical CAD plugin: STEP/NURBS import, NURBS surfacing, CNC
machinability DFM and ISO 286 tolerance checks. Reading .step files in
sculta requires this tool.

%package -n sculta-fem
Summary: FEM stress and deflection checker for Sculta
Group: Graphics

%description -n sculta-fem
Opt-in pure-Rust static linear-elastic 3D FEM stress and deflection
checker for Sculta.

%package -n sculta-print
Summary: 3D printing DFM audit addon for Sculta
Group: Graphics

%description -n sculta-print
Opt-in 3D printing DFM audit, orientation, heatmap and slicer-ready
.3mf/.step addon for Sculta.

%package -n sculta-sheet
Summary: Sheet metal addon for Sculta
Group: Graphics

%description -n sculta-sheet
Opt-in pure-Rust sheet metal bend math, layered R12 DXF flat-pattern
unfold and analytic folded solid builder for Sculta.

%prep
%setup -a1
%rust_prep
cargo-vendor-checksum --vendor vendor --all

%build
%rust_build
%rust_build \
  -p sculta-server \
  -p sculta-cad \
  -p sculta-fem \
  -p sculta-print \
  -p sculta-sheet \
  #

%install
%rust_install
%rust_install sculta-mcp
%rust_install sculta-server
%rust_install sculta-cad
%rust_install sculta-fem
%rust_install sculta-print
%rust_install sculta-sheet
install -Dpm 644 skills/%name/SKILL.md %buildroot%_datadir/%name/skills/SKILL.md

%files
%doc README.md
%_bindir/%name

%files -n sculta-mcp
%_bindir/sculta-mcp
%_datadir/%name

%files -n sculta-server
%_bindir/sculta-server

%files -n sculta-cad
%_bindir/sculta-cad

%files -n sculta-fem
%_bindir/sculta-fem

%files -n sculta-print
%_bindir/sculta-print

%files -n sculta-sheet
%_bindir/sculta-sheet

%changelog
* Tue Dec 29 2026 Dmitrii Fomchenkov <sirius@altlinux.org> 0.6.0-alt1
- initial build for ALT Linux
