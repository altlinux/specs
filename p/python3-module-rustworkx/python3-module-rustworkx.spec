%define _unpackaged_files_terminate_build 1
%define pypi_name rustworkx

%def_with check

Name:    python3-module-%pypi_name
Version: 0.18.1
Release: alt2

Summary: High-performance graph library for Python written in Rust
License: Apache-2.0 AND BSD-3-Clause
Group:   Development/Python3
Url: 	 https://www.rustworkx.org
Vcs:     https://github.com/Qiskit/rustworkx

Source: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-pyproject-installer
BuildRequires: python3-module-maturin
BuildRequires: python3-module-numpy
BuildRequires: rust
BuildRequires: rust-cargo
BuildRequires: /proc

%if_with check
BuildRequires: python3-module-fonttools
BuildRequires: python3-module-pytest
BuildRequires: python3-module-networkx
BuildRequires: python3-module-matplotlib
BuildRequires: python3-module-Pillow
BuildRequires: graphviz
# Graphviz requires system fonts to render node labels.
BuildRequires: fonts-ttf-dejavu
BuildRequires: python3-module-scipy
# numpy.testing is packaged separately in some ALT branches.
BuildRequires: python3-module-numpy-testing
%endif

# rustworkx.rustworkx.generators is an embedded PyO3 submodule.
%filter_from_requires /^python3(rustworkx\.rustworkx\.generators) < 0$/d

%description
rustworkx is a graph library for Python implemented in Rust.
It provides directed and undirected graphs, multigraphs, graph
generators, and algorithms for traversal, shortest paths, connectivity,
and centrality. Nodes and edges can store arbitrary Python objects.

%prep
%setup -a 1

cat >> .cargo/config.toml <<EOF

[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
export CARGO_NET_OFFLINE=true
export CARGO_PROFILE_RELEASE_DEBUG=2
%pyproject_build

%install
%pyproject_install

%check
export CARGO_NET_OFFLINE=true
# Run tests against the installed wheel outside the source tree to avoid
# importing the local rustworkx package. Skip the JPEG test because Graphviz
# in Sisyphus is built without JPEG output support.
%pyproject_run -- python3 -c \
    'import matplotlib as mpl; import matplotlib.pyplot; mpl.use("PS")'
%pyproject_run -- sh -c \
    'cd .. && exec python3 -m pytest --import-mode=importlib -rs \
    -k "not test_image_type or test_image_type_invalid_type" \
    %name-%version/tests'

%files
%doc *.md LICENSE
%python3_sitelibdir/%pypi_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Mon Dec 21 2026 Nikita Shmatko <nash@altlinux.org> 0.18.1-alt2
- Added numpy.testing as a test dependency.
- Added DejaVu fonts for Graphviz rendering tests.

* Wed Oct 28 2026 Nikita Shmatko <nash@altlinux.org> 0.18.1-alt1
- Initial build for Sisyphus.
