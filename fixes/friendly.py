"""Beginner-facing explanations for catalog repairs.

Technical commands and validation stay in the catalog. This module only builds
plain-language view data, so every front end explains repairs the same way.
"""

from __future__ import annotations

from typing import Any

GLOSSARY: tuple[dict[str, str], ...] = (
    {"term": "adapter", "meaning": "The Wi-Fi or Ethernet connection built into or plugged into your PC."},
    {"term": "ARP cache", "meaning": "A short-lived list Windows keeps of which device owns each local address."},
    {"term": "DHCP", "meaning": "The router service that automatically gives devices their network address."},
    {"term": "DNS", "meaning": "The service that turns website names like example.com into numeric addresses."},
    {"term": "firewall", "meaning": "Windows rules that decide which apps and connections are allowed."},
    {"term": "gateway", "meaning": "The router your PC uses to reach the internet."},
    {"term": "IP address", "meaning": "The numeric address that identifies your PC on a network."},
    {"term": "IPv6", "meaning": "The newer style of internet address, longer than the familiar 192.168-style address."},
    {"term": "MTU", "meaning": "The largest data packet that can travel across your connection without being split."},
    {"term": "NetBIOS", "meaning": "An older way Windows finds other computers by short names."},
    {"term": "network profile", "meaning": "A Windows setting that marks a network as Public or Private."},
    {"term": "proxy", "meaning": "A middle server that web traffic is sent through before reaching its destination."},
    {"term": "router", "meaning": "The box that shares one internet connection with devices at home or in an office."},
    {"term": "SMB", "meaning": "The method Windows uses to share files and printers over a network."},
    {"term": "split tunneling", "meaning": "A VPN setting that sends only work traffic through the VPN and the rest directly to the internet."},
    {"term": "TCP/IP", "meaning": "The core set of rules Windows uses to communicate over networks and the internet."},
    {"term": "VPN", "meaning": "A private connection that sends your traffic through another network, often for work."},
    {"term": "Wi-Fi profile", "meaning": "The saved network name and settings Windows uses to reconnect to Wi-Fi."},
    {"term": "Winsock", "meaning": "The Windows part that lets apps talk to the network."},
    {"term": "kill switch", "meaning": "A VPN safety feature that blocks traffic when the VPN disconnects."},
    {"term": "DoH", "meaning": "DNS over HTTPS, which hides name lookups inside encrypted web traffic."},
    {"term": "NRPT", "meaning": "A Windows rule that decides which DNS server to use for certain names, often with a VPN."},
    {"term": "saved credential", "meaning": "A username and password Windows remembers for a network location."},
    {"term": "auto-tuning", "meaning": "A Windows setting that adjusts how much data it sends before waiting for confirmation."},
)

_GLOSSARY_MAP = {item["term"]: item["meaning"] for item in GLOSSARY}


def _view(title: str, problem: str, action: str, how: str, steps: list[str], terms: list[str] | None = None) -> dict[str, Any]:
    return {
        "title": title,
        "problem": problem,
        "action": action,
        "how_it_works": how,
        "steps": steps,
        "terms": terms or [],
    }


_CONFIRM = "Review the plan and confirm you want to continue."
_WAIT = "Wait for NetScope to finish and show the result."


FRIENDLY_REPAIRS: dict[str, dict[str, Any]] = {
    "ADP-01": _view("Turn a network connection back on", "Your Wi-Fi or Ethernet connection is switched off in Windows.", "NetScope switches it back on so Windows can reconnect.", "Windows keeps a separate on/off switch for each connection. This turns that switch on without changing saved networks.", ["Open this repair and review what will change.", _CONFIRM, _WAIT], ["adapter"]),
    "ADP-02": _view("Restart a stuck network connection", "The connection says it is on, but websites and the router do not answer.", "NetScope briefly restarts the connection to clear its stuck state.", "A restart reloads the connection without deleting saved settings. You may see a short disconnect.", [_CONFIRM, "Keep other network work closed during the brief disconnect.", _WAIT], ["adapter", "gateway"]),
    "ADP-03": _view("Keep a connection awake", "Windows may turn your network connection off to save power, which drops the connection.", "NetScope stops Windows from powering down this connection while the PC is awake.", "The repair changes the power-saving option for this connection only. It does not change battery settings for the whole PC.", [_CONFIRM, _WAIT], ["adapter"]),
    "ADP-04": _view("Reload a network driver", "Windows reports that the network device has a problem, often shown as an error code.", "NetScope turns the device off and on again so Windows reloads its driver.", "The driver is the software Windows uses to talk to the network device. If the error returns, the driver may need to be updated or reinstalled.", [_CONFIRM, "Expect a short disconnect while the driver reloads.", _WAIT], ["adapter"]),
    "ADP-05": _view("Set connection speed automatically", "A wired connection is running at a very low speed, which can make the network feel slow.", "NetScope lets Windows and the router choose the best speed automatically.", "The repair changes only the speed setting on the affected connection. If the device does not support the setting, NetScope leaves it unchanged.", [_CONFIRM, _WAIT], ["adapter"]),
    "ADP-06": _view("Prefer the real network connection", "A virtual connection, such as a VPN or testing tool, is being chosen ahead of your real network connection.", "NetScope gives the real Wi-Fi or Ethernet connection priority.", "Windows uses a priority number when more than one connection can reach the same place. Lowering it for the real connection makes Windows choose it first.", [_CONFIRM, _WAIT], ["adapter", "VPN"]),
    "SVC-01": _view("Start the Wi-Fi service", "The Windows service that manages Wi-Fi has stopped, so Wi-Fi may be missing or unstable.", "NetScope sets the service to start automatically and starts it now.", "A service is a background part of Windows. This one finds networks and handles Wi-Fi connections.", [_CONFIRM, _WAIT], ["adapter"]),
    "SVC-02": _view("Start the address-assignment service", "The Windows service that asks the router for an address has stopped, so the PC may have no valid address.", "NetScope sets the service to start automatically and starts it now.", "This service talks to the router's automatic address service, called DHCP.", [_CONFIRM, _WAIT], ["DHCP", "IP address"]),
    "SVC-03": _view("Start the name-lookup service", "The Windows service that helps turn website names into addresses has stopped.", "NetScope sets the service to start automatically and starts it now.", "This service stores recent name lookups so websites open faster.", [_CONFIRM, _WAIT], ["DNS"]),
    "SVC-04": _view("Restart network location detection", "Windows may show the wrong network type or say there is no internet even when browsing works.", "NetScope restarts the two services that decide which network type Windows is using.", "These services check whether you are at home, work, or in public, then apply matching firewall rules.", [_CONFIRM, "The network type may refresh after the restart.", _WAIT], ["network profile", "firewall"]),
    "SVC-05": _view("Start the firewall support service", "A core service that the firewall and VPN filtering rely on has stopped.", "NetScope sets the service to start automatically and starts it now.", "This service filters network traffic. Other security features depend on it, so starting it can restore several things at once.", [_CONFIRM, _WAIT], ["firewall", "VPN"]),
    "SVC-06": _view("Start file and device sharing services", "Other computers may not see this PC, or shared files and printers may not work.", "NetScope starts the related sharing services and sets them to start automatically.", "These services let Windows advertise shared folders and find nearby devices on a trusted network.", [_CONFIRM, _WAIT], ["SMB", "network profile"]),
    "IP-01": _view("Get a fresh network address", "The PC gave itself a temporary address because the router did not provide one.", "NetScope releases and renews the address, then restarts the connection and the address service if needed.", "A lease is the temporary address a router lends to your PC. Renewing asks the router for a usable one again.", [_CONFIRM, "If no router answer is found, the problem may be with the router or cable rather than this PC.", _WAIT], ["DHCP", "IP address", "router"]),
    "IP-02": _view("Refresh an old network address", "The PC kept an address from a different network after moving, so it no longer fits the current router.", "NetScope releases the old address and asks the current router for a new one.", "Addresses belong to a particular network range, much like houses belong to a street. This repair moves the PC onto the current street.", [_CONFIRM, _WAIT], ["DHCP", "IP address", "router"]),
    "IP-03": _view("Stop using a conflicting address", "Windows found another device using the same address as this PC.", "NetScope switches this PC to automatic address assignment and removes the conflicting manual address.", "Two devices with the same address confuse the network. Automatic assignment asks the router to give this PC its own address.", [_CONFIRM, "Saved manual DNS settings are recorded before they are removed.", _WAIT], ["IP address", "DHCP", "DNS"]),
    "IP-04": _view("Use automatic network settings", "A manually entered address does not match the network this PC is on.", "NetScope switches this PC to automatic address assignment instead of guessing new numbers.", "Manual settings are only correct for one specific network. Automatic settings let the router supply values that fit wherever you are.", [_CONFIRM, _WAIT], ["IP address", "DHCP", "gateway"]),
    "IP-05": _view("Restore the route to the internet", "The PC does not have a working route for traffic leaving the local network.", "NetScope removes the broken route and renews the address so Windows can create a correct one.", "A default route is the path Windows uses when it does not know a more specific way to go. Without it, only local devices are reachable.", [_CONFIRM, _WAIT], ["gateway", "router"]),
    "IP-06": _view("Remove a stale network route", "Old or duplicate route entries, often left by VPNs or virtual tools, are confusing Windows.", "NetScope removes the specific old route. A full route clear is offered only as a later option.", "Routes are directions Windows keeps for reaching networks. Removing one stale entry is safer than clearing them all.", [_CONFIRM, "Avoid the full clear if you use a VPN; it can disconnect it until you reconnect.", _WAIT], ["VPN", "router"]),
    "IP-07": _view("Check overlapping virtual networks", "A virtual tool such as Docker, WSL, Hyper-V, or a VPN uses the same address range as your real network.", "NetScope explains the overlap and points to the setting that must be changed.", "This cannot be safely changed from this PC alone. The virtual tool's address range or its priority needs to be adjusted.", ["Read the explanation carefully.", "Change the address range in the virtual tool or its administrator console.", "Run a check again after the change."], ["VPN", "IP address"]),
    "IP-08": _view("Try IPv4 first", "The PC tries the newer IPv6 addresses first, but IPv6 is not working, so websites may hang.", "NetScope applies a Windows setting that prefers IPv4, then asks you to restart.", "This is a workaround, not an IPv6 repair. IPv6 still needs to be fixed by whoever manages the network.", [_CONFIRM, "Restart the PC when prompted so the setting takes effect.", _WAIT], ["IPv6", "IP address"]),
    "IP-09": _view("Add the missing router address", "The PC has an address but no router, so it can reach only the local network.", "NetScope first renews the address. If Windows still has no router, it adds the detected router address.", "The router address is the doorway Windows uses to reach the internet. NetScope looks for clues from the router before adding it.", [_CONFIRM, _WAIT], ["gateway", "router", "DHCP"]),
    "LAN-01": _view("Clear old local device mappings", "Windows is remembering an old or wrong local device address, so the router or a nearby device cannot be reached.", "NetScope clears the saved local mappings in small steps, restarting the connection only if needed.", "The ARP cache is a short-term notebook of which device owns each local address. Clearing it makes Windows ask again.", [_CONFIRM, _WAIT], ["ARP cache", "gateway"]),
    "LAN-02": _view("Check local network equipment", "The PC cannot get any answer from the router on the local network.", "NetScope explains what to check outside this PC; it does not change anything automatically.", "If the router does not answer after its cached mapping is cleared, the cause is usually a cable, switch port, Wi-Fi connection, or the router itself.", ["Check the cable or Wi-Fi connection.", "Restart the router or access point if it is safe to do so.", "Try another switch port or ask the network administrator."], ["ARP cache", "router"]),
    "LAN-03": _view("Check access to nearby devices", "The router and internet work, but other devices on the same network do not answer.", "NetScope explains that the network may be separating devices and suggests safe checks.", "Guest Wi-Fi and access point isolation deliberately stop devices from seeing each other. A device's own firewall can also block replies.", ["Confirm both devices are on the same network, not Guest Wi-Fi.", "Try reaching the other device by its address.", "Check the other device's sharing or firewall settings."], ["firewall", "network profile"]),
    "LAN-04": _view("Mark a trusted network as Private", "A trusted home or work network is marked Public, which blocks discovery and sharing.", "NetScope changes this network to Private after you confirm that you trust it.", "Windows uses Public for places like cafes and Private for networks you trust. Private allows nearby devices and sharing.", [_CONFIRM, "Only continue for a network you trust.", _WAIT], ["network profile", "firewall"]),
    "LAN-05": _view("Allow finding and sharing with nearby devices", "Windows firewall rules that allow device discovery or file sharing are turned off.", "NetScope turns the built-in discovery and sharing rule groups back on for the current network type.", "These rules let trusted devices see this PC and let this PC see them. They do not open the internet to everyone.", [_CONFIRM, _WAIT], ["firewall", "network profile", "SMB"]),
    "LAN-06": _view("Fix older device-name lookups", "Reaching a device by \\NAME fails, but reaching it by address works.", "NetScope clears the old name list and turns on the older name lookup method.", "NetBIOS is an older way Windows finds devices by short names. It is still needed by some printers and older shared folders.", [_CONFIRM, _WAIT], ["NetBIOS"]),
    "LAN-07": _view("Check file-sharing access", "A device answers basic network checks, but the file-sharing connection is blocked.", "NetScope explains where the block usually comes from and suggests safe checks.", "File sharing uses a specific network route. A firewall on the other device, or security software, can block it even when basic pings work.", ["Confirm you are on the right network.", "Check the other device's firewall or sharing settings.", "Ask the network administrator if access is restricted."], ["SMB", "firewall"]),
    "LAN-08": _view("Turn on modern file sharing", "The Windows part that handles modern file sharing has been turned off.", "NetScope turns it back on. It never enables the old, insecure SMB1 mode.", "SMB2 and SMB3 are the current safe file-sharing methods. Older SMB1 is intentionally left off.", [_CONFIRM, _WAIT], ["SMB"]),
    "LAN-09": _view("Understand an old device that needs unsafe access", "An old device asks for an insecure sharing mode that modern Windows blocks by default.", "NetScope explains the problem and never enables the insecure mode automatically.", "Turning on SMB1 or guest access can expose your files. Changing the old device or replacing it is safer.", ["Ask whether the device can be updated.", "Do not enable SMB1 without expert guidance.", "Ask an administrator if legacy access is required."], ["SMB"]),
    "LAN-10": _view("Understand a file-sharing security mismatch", "One side requires file-sharing signatures and the other does not, so access fails.", "NetScope explains the mismatch and does not weaken Windows security.", "Signatures prove that file-sharing traffic has not been changed. Turning them off can make the connection less safe.", ["Confirm the account and password are correct.", "Ask the owner of the other device to fix its security setting.", "Do not disable signing without an administrator's approval."], ["SMB"]),
    "LAN-11": _view("Forget an old saved password", "Windows keeps an old saved password for a shared folder, causing repeated password prompts or access denied messages.", "NetScope removes that one saved password so you can enter the correct one again.", "A saved credential is a password Windows remembers. Removing it affects only the named shared location.", [_CONFIRM, "Enter the correct password when Windows asks again.", _WAIT], ["saved credential", "SMB"]),
    "DNS-01": _view("Clear old name-lookup answers", "Windows is remembering name-lookup answers that disagree with the real result.", "NetScope clears the saved answers and refreshes this PC's registered names.", "A DNS cache is a short-term memory of website names. Clearing it forces Windows to ask again.", [_CONFIRM, _WAIT], ["DNS"]),
    "DNS-02": _view("Use working name servers", "The name servers Windows is using are not answering, while basic internet connections work.", "NetScope returns to automatic name servers first and can temporarily use public ones if needed.", "Name servers translate website names into addresses. Automatic settings usually come from your router or internet provider.", [_CONFIRM, _WAIT], ["DNS", "router"]),
    "DNS-03": _view("Remove custom name overrides", "Special entries in the hosts file are redirecting website names.", "NetScope backs up the hosts file and removes only the chosen entries.", "The hosts file can override normal name lookup. It is sometimes used by blocklists or test tools.", [_CONFIRM, _WAIT], ["DNS"]),
    "DNS-04": _view("Check VPN name lookup", "Internal work names fail only while the VPN is connected.", "NetScope clears the name cache and explains that the VPN may need to be reconnected.", "VPNs often use a private name server for internal names. Windows rules decide which names go through it.", ["Disconnect and reconnect the VPN.", "Try the internal name again.", "Ask your VPN administrator if it still fails."], ["VPN", "DNS", "NRPT"]),
    "DNS-05": _view("Understand encrypted name lookup settings", "Name lookup fails only when encrypted DNS is required.", "NetScope explains the setting and does not guess a replacement server.", "DNS over HTTPS hides name lookups inside encrypted web traffic. A wrong server can make all names fail.", ["Check the encrypted DNS setting in Windows Settings.", "Ask your network or security administrator for the correct server.", _WAIT], ["DNS", "DoH"]),
    "NET-01": _view("Open the sign-in page", "A Wi-Fi network is redirecting you to a page that must be accepted before the internet works.", "NetScope opens a plain web page so the sign-in page can appear.", "This is common in hotels, cafes, and guest networks. NetScope does not enter anything for you.", ["Open the repair and follow the page that appears.", "Accept or sign in as required by that network.", "Run a check again afterwards."], ["router"]),
    "NET-02": _view("Refresh Windows internet detection", "Windows says there is no internet, but web browsing works.", "NetScope restarts the services that check internet access, then restarts the connection if needed.", "Windows uses a small web check to decide whether you are online. If that check is stuck, the status can be wrong.", [_CONFIRM, "Allow a moment for the status to refresh.", _WAIT], ["adapter", "proxy"]),
    "NET-03": _view("Remove an old system proxy", "Updates or store apps use an old proxy that no longer works.", "NetScope resets the Windows-wide proxy to direct internet access.", "A proxy is a middle server for web traffic. This setting affects system tools, not necessarily your browser.", [_CONFIRM, _WAIT], ["proxy"]),
    "NET-04": _view("Turn off a dead browser proxy", "Your user proxy setting is on but the proxy server does not answer.", "NetScope turns that proxy setting off and saves the old value for rollback.", "This is the proxy setting used by many browser apps. Removing a dead proxy restores direct connections.", [_CONFIRM, _WAIT], ["proxy"]),
    "NET-05": _view("Remove a broken automatic proxy address", "Windows cannot download the automatic proxy settings file.", "NetScope removes the broken address so connections are no longer sent through it.", "A PAC address tells Windows where to fetch proxy rules. If the file cannot be downloaded, connections can stall.", [_CONFIRM, _WAIT], ["proxy"]),
    "NET-06": _view("Resynchronize the clock", "The PC clock is more than a few minutes wrong, which can break secure websites.", "NetScope starts the Windows Time service and asks it to resynchronize.", "Secure websites check the date and time. A clock that is far off can make them refuse the connection.", [_CONFIRM, _WAIT], ["DNS"]),
    "NET-07": _view("Allow blocked network traffic", "A Windows firewall rule is blocking the app or connection you are trying to use.", "NetScope first enables the matching built-in rule groups. A full firewall reset is only a later, high-risk option.", "Firewall rules decide which programs can send or receive traffic. A full reset removes custom rules, so it asks for extra confirmation.", [_CONFIRM, "Avoid a full firewall reset unless you understand which custom rules will be removed.", _WAIT], ["firewall"]),
    "NET-08": _view("Understand possible security software interference", "Third-party security software may be filtering network traffic.", "NetScope explains the finding and does not change the security product automatically.", "Temporarily pausing network protection can be useful for a test, but it must be turned back on afterwards.", ["Temporarily pause the product's network filtering only if you are comfortable doing so.", "Test the connection again.", "Turn protection back on immediately."], ["firewall"]),
    "NET-09": _view("Adjust for small-packet-only connections", "Small network checks work, but larger web pages or VPN traffic stalls.", "NetScope sets the connection to the largest packet size that the path can carry.", "The path may not handle full-size packets. Lowering this limit keeps traffic moving, but the setting is temporary and returns after restart.", [_CONFIRM, _WAIT], ["MTU", "VPN"]),
    "NET-10": _view("Restore automatic transfer tuning", "A Windows setting that adjusts transfer size has been turned off, which can slow downloads.", "NetScope restores the normal automatic setting.", "TCP auto-tuning helps Windows send the right amount of data before waiting for confirmation.", [_CONFIRM, _WAIT], ["TCP/IP", "auto-tuning"]),
    "NET-11": _view("Widen the available connection slots", "Under heavy use, Windows runs out of short-lived connection slots and connections start failing at random.", "NetScope widens the range and allows old slots to be reused sooner, then asks you to restart.", "This affects many connections at once, so NetScope records the old values and a restart is required.", [_CONFIRM, "Restart the PC when prompted.", _WAIT], ["TCP/IP"]),
    "VPN-01": _view("Let internet traffic bypass the VPN", "The VPN is sending all traffic through it, so normal websites stop working while internal sites still work.", "NetScope enables split tunneling for this Windows VPN.", "Split tunneling sends work traffic through the VPN and everything else directly to the internet.", [_CONFIRM, "Reconnect the VPN if it is currently connected.", _WAIT], ["VPN", "split tunneling", "gateway"]),
    "VPN-02": _view("Check overlapping VPN and local networks", "The VPN and the local network use the same address range, so Windows cannot tell them apart.", "NetScope explains that one range must change and does not guess which one.", "Only the network administrator can safely change the range used by the VPN or office network.", ["Ask which address range the VPN or office network should use.", "Change that range in its management console.", "Reconnect and run a check again."], ["VPN", "IP address"]),
    "VPN-03": _view("Clean up after a VPN disconnect", "The VPN is gone but Windows still has its old directions and name settings.", "NetScope removes the leftover route, clears old name answers, and restarts the real connection.", "A stale route is like an old signpost pointing to a road that no longer exists.", [_CONFIRM, _WAIT], ["VPN", "DNS", "router"]),
    "VPN-04": _view("Adjust VPN packet size", "Small VPN checks work, but large transfers stall.", "NetScope lowers the VPN connection's packet size to a safer value.", "A VPN adds extra wrapping to each packet, so the usable size is often smaller than on a normal connection.", [_CONFIRM, "Reconnect the VPN if needed.", _WAIT], ["VPN", "MTU"]),
    "VPN-05": _view("Understand VPN IPv6 leaks", "Some traffic may be using IPv6 outside the VPN tunnel.", "NetScope explains the finding and does not disable IPv6 automatically.", "Turning IPv6 off can break sites or services that need it. The safer fix is in the VPN client settings.", ["Check the VPN client's IPv6 or leak-protection setting.", "Reconnect the VPN.", "Ask the VPN provider if it still leaks."], ["VPN", "IPv6"]),
    "VPN-06": _view("Understand a VPN kill switch block", "Traffic is blocked while the VPN is down because a safety feature is active.", "NetScope explains the setting and does not change the VPN client.", "A kill switch protects privacy by blocking traffic when the tunnel drops. It can also block local access until the VPN is back.", ["Reconnect the VPN.", "Check the client's kill switch or local-network exception setting.", "Ask the VPN provider if access stays blocked."], ["VPN", "kill switch"]),
    "WIFI-01": _view("Forget and recreate a Wi-Fi network", "A saved Wi-Fi network fails after the router or its security settings changed.", "NetScope saves a backup of the profile, removes it, and lets Windows ask you to set it up again.", "Old saved settings can stop matching the router. You will need to enter the Wi-Fi password again.", [_CONFIRM, "Have the Wi-Fi password ready.", "Select the network and enter the password again."], ["Wi-Fi profile"]),
    "WIFI-02": _view("Improve a weak or busy Wi-Fi connection", "The signal is weak or nearby networks are using the same channel.", "NetScope gives clear steps to improve the connection; it does not change the router automatically.", "Moving closer, using a less crowded band, or changing the router channel often helps.", ["Move closer to the router if possible.", "Try the 5 GHz or 6 GHz network if your device supports it.", "Ask the router administrator about changing the channel."], ["adapter"]),
    "WIFI-03": _view("Collect a Wi-Fi report", "A Wi-Fi problem needs more detail than a quick check can provide.", "NetScope generates the Windows Wi-Fi report and opens it for review.", "The report records connection attempts and signal details. It is evidence to share with support; it does not change settings.", [_CONFIRM, "Attach the report when asking for help."], ["Wi-Fi profile"]),
    "WIFI-04": _view("Check whether Wi-Fi is switched off", "The Wi-Fi device is present but its radio is off.", "NetScope explains how to switch it back on; it does not toggle the radio automatically.", "Many laptops have a keyboard key, a hardware switch, or a Windows setting that turns Wi-Fi off.", ["Check the keyboard Wi-Fi key or hardware switch.", "Turn Wi-Fi on in Windows Settings.", "Run a check again."], ["adapter"]),
    "STK-01": _view("Reset Windows network software", "The Windows network software that apps use is corrupted, causing broad connection errors.", "NetScope resets it and asks you to restart.", "Winsock is the part of Windows that lets apps talk to the network. A reset returns it to its normal state.", [_CONFIRM, "Save your work; a restart is required.", _WAIT], ["Winsock", "TCP/IP"]),
    "STK-02": _view("Reset core network settings", "The main Windows network settings are damaged after updates, malware, or removed filtering software.", "NetScope resets IPv4 and IPv6 settings and asks you to restart.", "This is a deeper reset than a connection restart. It can remove manually entered address and DNS settings.", [_CONFIRM, "Save your work and note any custom network settings first.", _WAIT], ["TCP/IP", "DNS", "IP address"]),
    "STK-03": _view("Run the full safe reset sequence", "Several targeted repairs did not solve the problem.", "NetScope runs the standard release, cache clear, and reset steps, then asks you to restart.", "This is a last-reset option before Windows' own Network reset. It asks for extra confirmation because it changes several settings.", [_CONFIRM, "Save your work and note custom network settings first.", "Restart when prompted."], ["TCP/IP", "DNS", "Winsock"]),
    "STK-04": _view("Understand Windows Network reset", "Nothing else worked and a full Windows reset is being considered.", "NetScope explains what Windows Network reset removes; it does not run it for you.", "This Windows option removes and reinstalls network adapters. Saved Wi-Fi passwords, VPNs, and virtual adapters may be lost.", ["Back up passwords and VPN details first.", "Run Network reset from Windows Settings only when you are ready.", "Reconnect to Wi-Fi and run a check again."], ["adapter", "VPN", "Wi-Fi profile"]),
}

_RISK_LABELS = {
    "low": "Small change",
    "medium": "Needs care",
    "high": "Use caution",
}

_RISK_HELP = {
    "low": "This changes one setting and can usually be rolled back.",
    "medium": "This changes network settings, so NetScope saves a safety copy first.",
    "high": "This can affect more than one setting and asks for extra confirmation.",
}


def glossary_terms(names: list[str]) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []
    seen: set[str] = set()
    for name in names:
        if name in seen or name not in _GLOSSARY_MAP:
            continue
        seen.add(name)
        result.append({"term": name, "meaning": _GLOSSARY_MAP[name]})
    return result


def friendly_repair(entry: Any) -> dict[str, Any]:
    """Return a plain-language view of a catalog repair without changing it."""

    view = FRIENDLY_REPAIRS.get(str(getattr(entry, "id", "")))
    if view is None:
        title = str(getattr(entry, "name", "Network repair") or "Network repair")
        problem = str(getattr(entry, "symptom", "") or "This network problem was detected.")
        action = str(getattr(entry, "explanation", "") or "NetScope applies the saved repair steps.")
        how = "NetScope follows the repair plan saved for this finding and saves a safety copy first."
        steps = [_CONFIRM, _WAIT]
        terms: list[str] = []
    else:
        title = view["title"]
        problem = view["problem"]
        action = view["action"]
        how = view["how_it_works"]
        steps = list(view["steps"])
        terms = list(view["terms"])

    risk = str(getattr(entry, "risk", "low") or "low").lower()
    detection_only = bool(getattr(entry, "detection_only", False))
    return {
        "id": str(getattr(entry, "id", "")),
        "title": title,
        "problem": problem,
        "action": action,
        "how_it_works": how,
        "steps": steps,
        "terms": glossary_terms(terms),
        "risk_label": _RISK_LABELS.get(risk, "Needs care"),
        "risk_help": _RISK_HELP.get(risk, _RISK_HELP["medium"]),
        "admin_notice": "NetScope must be running as administrator for this repair." if getattr(entry, "admin", False) else "No administrator rights are needed.",
        "restart_notice": "A restart may be needed after this repair." if getattr(entry, "reboot", False) else "A restart is not expected.",
        "detection_only_notice": "This option explains the problem only. NetScope does not change anything for it." if detection_only else "Nothing changes until you review and confirm the plan.",
        "detection_only": detection_only,
    }
