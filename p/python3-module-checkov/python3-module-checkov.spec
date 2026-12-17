%define _unpackaged_files_terminate_build 1

%define pypi_name checkov

%def_with check

Name:    python3-module-%pypi_name
Version: 3.3.22
Release: alt1

Summary: Security scanner for infrastructure as code
License: Apache-2.0
Group:   Development/Python3
Url: 	 https://www.checkov.io/
Vcs:     https://github.com/bridgecrewio/checkov

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-yaml

%if_with check
BuildRequires: python3-module-ecdsa
BuildRequires: python3-module-pytest-xdist
BuildRequires: python3-module-bc-jsonpath-ng
BuildRequires: python3-module-parameterized
BuildRequires: python3-module-jmespath
BuildRequires: python3-module-networkx
BuildRequires: python3-module-pytest-mock
BuildRequires: python3-module-boto3
BuildRequires: python3-module-jsonschema
BuildRequires: python3-module-termcolor
BuildRequires: python3-module-colorama
BuildRequires: python3-module-aiohttp
BuildRequires: python3-module-tqdm
BuildRequires: python3-module-junit-xml
BuildRequires: python3-module-bc-hcl2
BuildRequires: python3-module-dpath
BuildRequires: python3-module-tabulate
BuildRequires: python3-module-rustworkx
BuildRequires: python3-module-pycep-parser
BuildRequires: python3-module-pydantic
BuildRequires: python3-module-cachetools
BuildRequires: python3-module-responses
BuildRequires: python3-module-bc-detect-secrets
BuildRequires: python3-module-docker
BuildRequires: python3-module-configargparse
BuildRequires: python3-module-prettytable
BuildRequires: python3-module-cyclonedx
BuildRequires: python3-module-GitPython
BuildRequires: python3-module-dockerfile-parse
BuildRequires: python3-module-aioresponses
BuildRequires: python3-module-click-default-group
BuildRequires: python3-module-time-machine
BuildRequires: python3-module-unidiff
BuildRequires: python3-module-cloudsplaining
BuildRequires: python3-module-spdx-tools
BuildRequires: python3-module-asteval
BuildRequires: python3-module-aiodns
BuildRequires: python3-module-pytest-asyncio
%endif

# Guarded and indirect runtime imports.
Requires: python3-module-GitPython
Requires: python3-module-aiodns

# Checkov requires the Bridgecrew forks.
Requires: python3-module-bc-detect-secrets
%add_python3_req_skip hcl2
Requires: python3-module-bc-hcl2

BuildArch: noarch

Source: %name-%version.tar

Patch0: checkov-3.3.22-alt-cyclonedx.patch
Patch1: checkov-3.3.22-alt-tests.patch
Patch2: checkov-3.3.22-alt-bicep-property-selectors.patch
Patch3: checkov-3.3.22-alt-terraform-module-cache.patch
Patch4: checkov-3.3.22-alt-helm-version.patch
Patch5: checkov-3.3.22-alt-terraform-json-input.patch
Patch6: checkov-3.3.22-alt-csv-output-directory.patch
Patch7: checkov-3.3.22-alt-csv-output-routing.patch

%description
Checkov is a command-line tool that scans infrastructure as code for
security misconfigurations. It checks Terraform, AWS CloudFormation,
Kubernetes manifests, Dockerfiles, and Azure Bicep files against
built-in and custom policies. It can run locally or in CI pipelines.

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install

# Remove the Windows launcher and upstream integration tests.
rm -f %buildroot%_bindir/checkov.cmd
rm -rf %buildroot%python3_sitelibdir/cdk_integration_tests \
       %buildroot%python3_sitelibdir/sast_integration_tests

%check
# Run offline and disable xdist for pytest 9.0 subtests.
export NO_INTERNET=YES
export PYTEST_ADDOPTS="-o addopts="

# Exclude tests affected by registry leaks, stale XML snapshots, CSV row order,
# terminal detection, pytest arguments, or import order.
%pyproject_run_pytest tests \
    --deselect=tests/cloudformation/graph/checks/test_yaml_policies_with_runner.py::test_connected_node_in_results_is_never_tuple \
    --deselect=tests/sca_image/test_output_reports.py::test_get_cyclonedx_report \
    --deselect='tests/sca_package_2/test_output_reports.py::test_get_cyclonedx_report[1.2]' \
    --deselect='tests/sca_package_2/test_output_reports.py::test_get_cyclonedx_report[1.3]' \
    --deselect='tests/sca_package_2/test_output_reports.py::test_get_cyclonedx_report[1.4]' \
    --deselect=tests/sca_package_2/test_output_reports.py::test_get_csv_report \
    --deselect=tests/sca_image/test_output_reports.py::test_console_output_in_tty \
    --deselect=tests/sca_package_2/test_output_reports.py::test_console_output_in_tty \
    --deselect=tests/test_main.py::test_run \
    --deselect=tests/common/external_checks/verification/test_regression.py::test_verification_package_does_not_import_cryptography

%files
%doc *.md LICENSE
%_bindir/%pypi_name
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Thu Dec 17 2026 Nikita Shmatko <nash@altlinux.org> 3.3.22-alt1
- Initial build for Sisyphus.
