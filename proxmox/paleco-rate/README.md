# PALECO rate reader (container 106)

> ### 💬 In plain words
> PALECO posts its new price every month **as a picture**. This small program looks for a new picture twice a day, reads the residential price from it, updates Home Assistant, and sends an alert to Kevin's and Emilyn's phones. If it is not sure about the number, it **changes nothing** and asks Kevin to check.

```mermaid
flowchart TD
    A["🌐 PALECO rates page<br/>checked 8 AM and 6 PM"] --> B{"New month<br/>posted?"}
    B -- No --> Z["Wait for the next check"]
    B -- Yes --> C["🖼️ Read the picture<br/>in two different ways"]
    C --> D{"Same number both times,<br/>right month, normal price?"}
    D -- Yes --> E["🏡 Update Home Assistant"] --> F["📱 Alert: old and new price"]
    D -- No --> G["📱 Alert: please check.<br/>Nothing is changed"]
```

## Safety checks

- The month in the picture matches the post.
- Two different readings give the same number, with four decimals.
- The price is between ₱5 and ₱25, and within 25% of the last one.
- Home Assistant checks the price again before using it.
- If the PALECO page cannot be read for 7 days, one alert is sent.

## Where things are

| What | Where |
|---|---|
| Program | container 106, `/usr/local/bin/paleco_rate.py` ([copy](paleco_rate.py)) |
| Schedule | `paleco-rate.timer` and `paleco-rate.service` |
| Private Home Assistant address | `/etc/paleco-rate.env` (never put this in the repo) |
| Last month handled | `/var/lib/paleco-rate/state.json` |
| Home Assistant automation | [Energy: Auto-update PALECO rate](automation.yaml) |
| Value it updates | `input_number.paleco_residential_rate` (price per kWh; the ₱5.60 fixed charge is not included) |

## Commands (laptop server shell)

```sh
pct exec 106 -- python3 /usr/local/bin/paleco_rate.py --test 3    # read recent pictures, send nothing
pct exec 106 -- systemctl start paleco-rate                       # check now
pct exec 106 -- journalctl -u paleco-rate -n 20 --no-pager -o cat # what it did
```

## Rebuilding it (new laptop or lost container)

Add the [automation](automation.yaml) to Home Assistant first if it is missing. Then, on a computer with SSH to the laptop server:

```sh
scp -r proxmox/paleco-rate root@192.168.88.230:/root/
ssh -t root@192.168.88.230 'cd /root/paleco-rate && bash install.sh'           # preview
ssh -t root@192.168.88.230 'cd /root/paleco-rate && bash install.sh --apply'   # build
```

It stops without changing anything if number 106 is already used.

## Updating the program

```sh
# in the home-lab folder, on a computer with SSH to the laptop server
scp proxmox/paleco-rate/paleco_rate.py root@192.168.88.230:/tmp/
ssh root@192.168.88.230 'pct push 106 /tmp/paleco_rate.py /usr/local/bin/paleco_rate.py --perms 755'
```

## Turning it off

```sh
pct exec 106 -- systemctl disable --now paleco-rate.timer
```

Then turn off the automation in Home Assistant and enter the price by hand each month.
