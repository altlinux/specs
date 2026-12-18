%define _unpackaged_files_terminate_build 1
%define jrpc_name jrpc-repl
%define jrpc_mod jrpc_repl
%define pymcp_name pymcp-repl
%define pymcp_mod pymcp_repl

Name: %pymcp_name
Version: 0.2.0
Release: alt1

Group: Development/Other
Summary: A manual MCP REPL over STDIO
License: GPLv2+
Url: https://altlinux.space/pymcp-repl
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools) python3(wheel)

Requires: python3-module-%pymcp_name = %version-%release

%description
pymcp-repl is a manual MCP client for STDIO MCP servers:
an interactive tool-call MCP REPL over STDIO built on the
jrpc-repl raw JSON-RPC client.

%package -n python3-module-%pymcp_name
Group: Development/Python3
Summary: A manual MCP REPL over STDIO Python module
BuildArch: noarch
Requires: python3-module-jsonschema
Requires: python3-module-%jrpc_name = %version-%release

%description -n python3-module-%pymcp_name
pymcp-repl is a manual MCP client for STDIO MCP servers:
an interactive tool-call MCP REPL over STDIO built on the
jrpc-repl raw JSON-RPC client.

This module contains the %pymcp_mod Python package.

%package -n jrpc-repl
Group: Development/Other
Summary: A manual JSON-RPC REPL over STDIO
BuildArch: noarch
Requires: python3-module-%jrpc_name = %version-%release

%description -n jrpc-repl
jrpc-repl is a low-level manual JSON-RPC client:
an interactive method-call JSON-RPC REPL over STDIO
to be used primarilly with MCP STDIO servers.

%package -n python3-module-%jrpc_name
Group: Development/Python3
Summary: A raw JSON-RPC REPL over STDIO Python module
BuildArch: noarch

%description -n python3-module-%jrpc_name
jrpc-repl is a low-level manual JSON-RPC client:
an interactive method-call JSON-RPC REPL over STDIO
to be used primarilly with MCP STDIO servers.

This module contains the %jrpc_mod Python package.

%prep
%setup

%build
pushd %jrpc_name
%pyproject_build
popd
pushd %pymcp_name
%pyproject_build
popd

%install
pushd %jrpc_name
%pyproject_install
popd
pushd %pymcp_name
%pyproject_install
popd

%files
%doc README.md
%_bindir/%pymcp_name

%files -n python3-module-%pymcp_name
%python3_sitelibdir/%pymcp_mod
%python3_sitelibdir/%{pyproject_distinfo %pymcp_name}

%files -n jrpc-repl
%doc README.md
%_bindir/%jrpc_name

%files -n python3-module-%jrpc_name
%python3_sitelibdir/%jrpc_mod
%python3_sitelibdir/%{pyproject_distinfo %jrpc_name}

%changelog
* Fri Dec 18 2026 Paul Wolneykien <manowar@altlinux.org> 0.2.0-alt1
- Better formatting of the builtin help.
- pymcp-repl: Drop the official Python MCP SDK.
- Use an abstract tool name in help.
- Fix: Full tool descriptions in the ls output.
- Fix: Quoted values in tool call arguments.

* Sat Oct 31 2026 Paul Wolneykien <manowar@altlinux.org> 0.1.0-alt2
- Fix: Switch dependency to python3-module-mcp >= 1.26.0.

* Wed Oct 28 2026 Paul Wolneykien <manowar@altlinux.org> 0.1.0-alt1
- Initial build for Sisyphus.
