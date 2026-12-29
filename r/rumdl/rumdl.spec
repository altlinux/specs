%global _unpackaged_files_terminate_build 1
%def_with check

Name: rumdl
Version: 0.4.5
Release: alt1
Summary: A high-performance Markdown linter
License: MIT
Group: Development/Tools
URL: https://rumdl.dev
VCS: https://github.com/rvben/rumdl

Source: %name-%version.tar
Source1: vendor.tar

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%if_with check
BuildRequires: git-core
%endif

%description
rumdl is a high-performance Markdown linter and formatter that
helps ensure consistency and best practices in your Markdown files.
Inspired by ruff's approach to Python linting, rumdl brings similar
speed and developer experience improvements to the Markdown ecosystem.

%prep
%setup -a1
%rust_prep

%build
%rust_build

%install
%rust_install

%check
# Timing-based tests are not stable in a build chroot.
# Upstream CI excludes perf::, linear_complexity, performance, scaling and
# benchmark tests from cargo nextest and runs them only in a separate
# retries-enabled profile, whereas cargo test runs all tests via libtest.
%rust_test -- \
    --test-threads=1 \
    --skip rules::md057_existing_relative_links::exact_case_tests::test_a_listing_answers_until_the_directory_changes \
    --skip format_proof::tests::source_fragments_never_prove_a_native_rewrite \
    --skip perf:: \
    --skip linear_complexity \
    --skip performance \
    --skip scaling \
    --skip benchmark

%files
%_bindir/%name

%changelog
* Tue Dec 29 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.4.5-alt1
- Updated to version 0.4.5.

* Thu Dec 24 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.4.4-alt1
- Updated to version 0.4.4.

* Sun Nov 22 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.5-alt1
- Updated to version 0.3.5.

* Wed Oct 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.2-alt1
- Updated to version 0.3.2.

* Sat Oct 10 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.79-alt1
- Updated to version 0.2.79.

* Wed Sep 30 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.78-alt1
- Updated to version 0.2.78.

* Wed Sep 23 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.77-alt1
- Updated to version 0.2.77.

* Tue Sep 22 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.75-alt1
- Updated to version 0.2.75.

* Sat Sep 19 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.74-alt1
- Updated to version 0.2.74.

* Sun Sep 13 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.73-alt1
- Updated to version 0.2.73.

* Sat Aug 29 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.62-alt1
- Updated to version 0.2.62.

* Thu Aug 13 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.55-alt1
- Updated to version 0.2.55.

* Sat Aug 08 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.52-alt1
- Updated to version 0.2.52.

* Mon Aug 03 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.49-alt1
- Updated to version 0.2.49.

* Sat Aug 01 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.48-alt1
- Updated to version 0.2.48.

* Sat Aug 01 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.47-alt1
- Updated to version 0.2.47.

* Thu Jul 30 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.46-alt1
- Updated to version 0.2.46.

* Mon Jul 27 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.43-alt1
- Updated to version 0.2.43.

* Fri Jul 24 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.2.41-alt1
- Initial build for ALT.
