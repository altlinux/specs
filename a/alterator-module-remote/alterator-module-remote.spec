Name: alterator-module-remote
Version: 0.8.2
Release: alt1

Summary: Module for accessing alterator d-bus interface on a remote machine
License: GPLv2
Group: System/Configuration/Other
URL: https://altlinux.space/alterator/alterator-module-remote

BuildRequires: cmake gcc rpm-build-licenses libjson-c-devel
BuildRequires: libgio-devel libpolkit-devel
# libsystemd-devel
BuildRequires: alterator-manager-devel >= 0.1.28

Requires: alterator-manager >= 0.1.28-alt1
Requires: libjson-c5 >= 0.17

Source: %name-%version.tar

%description
Alterator-manager module for accessing alterator d-bus interface on a
remote machine.

%prep
%setup -q

%build
%cmake -DCMAKE_BUILD_TYPE=Release
%cmake_build

%install
%cmakeinstall_std

%files
/usr/libexec/alterator/*

%changelog
* Mon Dec 14 2026 Ivan Savin <svn17@altlinux.org> 0.8.2-alt1
- Fix address parsing (kozyrevid@).

* Tue Dec 08 2026 Ivan Savin <svn17@altlinux.org> 0.8.1-alt1
- ci(svace): update (shishkovna@).
- Disable default timeout for forwarded method (alxvmr@).
- Fix uninformative messages. Error messages encountered when establishing a
  connection or invoking a remote method have become more informative.

* Mon Nov 16 2026 Ivan Savin <svn17@altlinux.org> 0.8.0-alt1
- ci(secret-check): change runner (shishkovna@).
- ci(svace): update workflow (shishkovna@).
- Instead of a PTY, file descriptors (FDs) are now used. They are passed
  within a special list object attached to the message. To retrieve the file
  descriptors from this list object, indices provided as method parameters are
  used.

* Tue Sep 29 2026 Ivan Savin <svn17@altlinux.org> 0.7.0-alt1
- Restrictions for users when using PTY. Now, if a PTY and a "password-agent
  d-bus name" are specified when establishing a connection, only the initiator
  (the process that established the connection) can use that connection. And
  when the initiating process terminates, the corresponding connection is
  closed. Thus, other processes will not be able to invoke methods of this
  subtree, and remote-polkit-agent requests for these methods will not be sent
  to the specified PTY.
- Remove unnecessary GDBusConnection. Instead, it uses the GDBusConnection
  from the method handler. Additionally, retrieving the PID by unique bus name
  has been moved to a separate function.
- Add missing mutex and remove unnecessary ones.

* Mon Sep 14 2026 Ivan Savin <svn17@altlinux.org> 0.6.2-alt1
- Add missing 'g_free' to prevent memory leak (shishkovna@).
- Make 'register_subtree' return zero if handlers_data is NULL (shishkovna@).
- Add missing 'return' to prevent double free (shishkovna@).
- Remove redundant handlers_data_free call (shishkovna@).

* Tue Sep 08 2026 Ivan Savin <svn17@altlinux.org> 0.6.1-alt1
- Migrate to new runners in .forgejo/workflows/clang-format.yml and
  .forgejo/workflows/secrets-check.yaml.
- Fix code formatting.

* Mon Sep 07 2026 Ivan Savin <svn17@altlinux.org> 0.6.0-alt1
- Add the ability to use hierarchical object paths.

* Tue Jun 30 2026 Ivan Savin <svn17@altlinux.org> 0.5.0-alt1
- The return value of the "GetConnections" method has been changed.
- Remove unnecessary parameter "remote_address" in function
  "receive_introspections".
- Add missing g_object_unref(stream).

* Fri Jun 19 2026 Ivan Savin <svn17@altlinux.org> 0.4.0-alt1
- Add "repeat_request" parameter to "SelectUser" call on the password agent.
  It is true if this is a retry after an incorrect password was entered.

* Mon Jun 08 2026 Ivan Savin <svn17@altlinux.org> 0.3.0-alt1
- Add "pty" parameter to "ShowResult" call in the password agent.

* Tue Jun 02 2026 Ivan Savin <svn17@altlinux.org> 0.2.0-alt1
- A boolean input parameter, "success", has been added to the "ShowResult"
  method of "Password agent". If authentication is successful, its value is
  set to true; otherwise, it is set to false.
- Methods for manipulating JSON have been replaced with library ones.

* Fri Apr 10 2026 Ivan Savin <svn17@altlinux.org> 0.1.5-alt2
- Update secret scan action to use alterator fork (the-nexi@).

* Fri Feb 27 2026 Ivan Savin <svn17@altlinux.org> 0.1.5-alt1
- Update .clang-format and CODESTYLE.md.
- Bringing the code to the described style.
- Add .forgejo/workflows/clang-format.yml.

* Wed Feb 18 2026 Ivan Savin <svn17@altlinux.org> 0.1.4-alt1
- Add signal retransmission from a remote. Signals from the
  org.altlinux.alterator sender on the remote machine are retransmitted to the
  local d-bus. The signal's object path and signal name fields are replaced. In
  the object path, two more sections are added before the last one. The first
  is the word 'connection'. The second is the connection name. The executor
  module appends a unique bus name to the signal name, replacing periods and
  colons with underscores. When retransmitting, the unique bus name is replaced
  with the connection name, separated by an underscore.

* Fri Jan 23 2026 Ivan Savin <svn17@altlinux.org> 0.1.3-alt3
- Add add secret scanning (alxvmr@).
- Add .clang-format and CODESTYLE.md.

* Tue Jul 08 2025 Ivan Savin <svn17@altlinux.org> 0.1.3-alt2
- Change the URL in the spec.

* Fri Apr 11 2025 Ivan Savin <svn17@altlinux.org> 0.1.3-alt1
- Add functionality allowing the manager to track whether the module is busy.
- Remove unnecessary checks. In case of failure on g_new0 and g_thread_new
  the program aborts.

* Wed Feb 26 2025 Ivan Savin <svn17@altlinux.org> 0.1.2-alt2
- Requirements update.

* Fri Nov 08 2024 Ivan Savin <svn17@altlinux.org> 0.1.2-alt1
- Fix return value of Disconnect method. Now it returns true if the kill signal
  was successfully sent to the remote-polkit-agent.
- Remove call to subtrees_info_table_stop_loop from register_subtree. The loop
  is not running at this point yet.
- Fix the description section in spec.

* Wed Oct 30 2024 Ivan Savin <svn17@altlinux.org> 0.1.1-alt1
- First working version.
