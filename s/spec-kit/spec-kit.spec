%define _unpackaged_files_terminate_build 1
%define pypi_name specify-cli
%define mod_name specify_cli
%def_with check

Name: spec-kit
Version: 1.5.1
Release: alt1

Summary: Toolkit to help you get started with Spec-Driven Development
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/specify-cli/
Vcs: https://github.com/github/spec-kit

BuildArch: noarch

Source0: %name-%version.tar
Source1: %pyproject_deps_config_name
Patch0: %name-%version-alt.patch

%filter_from_requires /^python-base$/d

Requires: python3-module-%pypi_name = %EVR

%pyproject_runtimedeps_metadata
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%if_with check
BuildRequires: /proc
BuildRequires: git
%pyproject_builddeps_metadata_extra pcsc
BuildRequires: python3-module-jsonschema
%endif

%package -n python3-module-%pypi_name
Summary: Python module for spec-kit
Group: Development/Python3
BuildArch: noarch

%description
An open source toolkit that allows you to focus on product scenarios and
predictable outcomes instead of vibe coding every piece from scratch.

%description -n python3-module-%pypi_name
Python module for spec-kit.

%prep
%setup
%autopatch -p1
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%check
# Some tests require network access or exact dependency-specific schemas.
%pyproject_run_pytest -vra \
    --deselect tests/integrations/test_cli.py::TestExtensionFlag::test_multiple_extensions_installed \
    --deselect tests/specify_cli/artifacts/test_mcp_info.py::test_artifact_info_discovery_has_exact_contract \
    --deselect tests/specify_cli/artifacts/test_mcp_list.py::test_artifact_list_discovery_has_exact_contract \
    --deselect tests/specify_cli/bundles/test_command_validate.py::test_validate_rejects_broken_reference \
    --deselect tests/specify_cli/bundles/test_references.py::test_community_step_is_not_treated_as_bundled \
    --deselect tests/specify_cli/bundles/test_references.py::test_unknown_reference_errors_online \
    --deselect tests/specify_cli/test_command_init.py::test_init_here_rollback_removes_a_commands_dir_created_before_the_first_write \
    --deselect tests/specify_cli/test_command_init.py::test_init_here_rollback_keeps_an_empty_directory_it_did_not_create \
    --deselect tests/specify_cli/test_mcp_version.py::test_specify_version_discovery_has_no_argument_schema_and_typed_output \
    --deselect tests/specify_cli/workflows/test_mcp.py::test_workflow_inventory_matches_actual_cli_and_server \
    --deselect tests/specify_cli/workflows/test_mcp_list.py::test_actual_discovery_schema_annotations_and_collision \
    --deselect tests/test_workflows.py::TestInitStep::test_failed_init_surfaces_inits_own_message \
    %nil

%files
%_bindir/specify

%files -n python3-module-%pypi_name
%python3_sitelibdir/%mod_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Dec 21 2026 Artem Krasovskiy <aibure@altlinux.org> 1.5.1-alt1
- Updated to 1.5.1.

* Wed Oct 28 2026 Artem Krasovskiy <aibure@altlinux.org> 1.2.4-alt1
- Updated to 1.2.4.

* Fri Jul 03 2026 Artem Krasovskiy <aibure@altlinux.org> 0.12.4-alt1
- Initial build for Sisyphus.
