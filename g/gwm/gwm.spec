%define _unpackaged_files_terminate_build 1

Name: gwm
Version: 1.11.0
Release: alt1
Summary: Worktree manager for the terminal.
License: MIT
Group: Development/Other
Url: https://github.com/kbrdn1/gwm-cli

Source0: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: rust-cargo
BuildRequires: git

%description
Git worktree manager for the terminal: CLI + TUI in Rust.
Creates the worktree, runs your project setup, links the GitHub issue.
Single binary, no git CLI needed.

%prep
%setup -a 1
%autopatch -p1
rm tests/tui_state_pty_overlay_tests.rs
rm tests/worktree_integration.rs

%build
mkdir -p .cargo
cat > .cargo/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%rust_build

%install
%rust_install

%check
%rust_test -- --skip new_creates_issue_from_template_then_creates_worktree --skip every_capture_ships_at_retina_density --skip a_link_that_moved_under_the_browser_does_not_come_back_as_stale_rows --skip a_modal_covered_by_the_browser_comes_back_holding_what_landed_meanwhile --skip a_modal_whose_link_held_still_is_restored_after_the_browser --skip the_pty_overlay_returns_to_the_view_it_covered

%files
%doc *.md
%_bindir/%name

%changelog
* Sat Dec 19 2026 Pavel Shilov <zerospirit@altlinux.org> 1.11.0-alt1
- updated from 1.9.0 to 1.11.0

* Thu Aug 27 2026 Pavel Shilov <zerospirit@altlinux.org> 1.9.0-alt1
- updated from 1.5.0 to 1.9.0

* Fri Jul 31 2026 Pavel Shilov <zerospirit@altlinux.org> 1.5.0-alt1
- Initial build for Sisyphus.
