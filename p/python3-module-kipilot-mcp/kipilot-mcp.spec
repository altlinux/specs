Name: python3-module-kipilot-mcp
Version: 0.4.0
Release: alt1

Summary: Model Context Protocol server for connecting AI agents to a running KiCad instance
License: Apache-2.0
Group: Development/Python
URL: https://pypi.org/project/kipilot-mcp
VCS: https://github.com/belaszalontai/kipilot-mcp

Source0: %name-%version.tar
Source1: pyproject_deps.json

# Upstream pins mcp>=1.8.0,<2; Sisyphus ships python3-module-mcp 2.3.0, which
# carries a mcp.server.fastmcp compatibility shim.  The package only uses
# FastMCP / @mcp.tool() / run(transport=...), the whole suite passes and the
# smoke check below imports the server and registers its tools under mcp 2.x,
# so the upper bound is dropped to keep the metadata satisfiable.
Patch0: relax-mcp-bound.patch

Autoreq: yes, nopython3
%pyproject_runtimedeps_metadata

BuildArch: noarch
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata
%pyproject_builddeps_metadata_extra dev
%pyproject_builddeps_check

%description
%summary

%prep
%setup
%patch0 -p1
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%check
# The schematic, library and PNG-export tools need the KiCad 11 IPC surface
# (upstream README: "KiCad 11 requirement"; KiCad 10.0.x registers only
# GetOpenDocuments on the schematic API handler).  Sisyphus ships KiCad 10.x,
# matched by python3-module-kicad-python 0.9.3, which has no kipy.schematic*,
# kipy.board_jobs or kipy.board_rules modules: two test modules fail at import
# and four BOM export tests need kipy.schematic_jobs.BOMFormatSettings.  The
# server itself degrades gracefully through kipilot_mcp.kipy_compat (explicit
# capability error), so these tests are deselected rather than the runtime
# package being crippled.
%pyproject_run_pytest \
    --ignore tests/test_ipc_client_schematic_write.py \
    --ignore tests/test_ipc_client_v030.py \
    --deselect tests/test_ipc_client_v040.py::test_export_schematic_bom_defaults_to_csv_preset \
    --deselect tests/test_ipc_client_v040.py::test_export_schematic_bom_fills_fields_for_partial_settings \
    --deselect tests/test_ipc_client_v040.py::test_export_schematic_bom_reports_failed_job \
    --deselect tests/test_ipc_client_v040.py::test_export_schematic_bom_accepts_new_format_fields
# Smoke check for Patch0: the server module must import and register its tools
# against the distribution's python3-module-mcp 2.x compatibility shim.
%pyproject_run -- python3 -c 'import kipilot_mcp.server as s; assert s.mcp is not None'

%files
%_bindir/kipilot-mcp
%python3_sitelibdir/kipilot_mcp
%python3_sitelibdir/kipilot_mcp-%version.dist-info

%changelog
* Fri Dec 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.4.0-alt1
- 0.4.0 released

