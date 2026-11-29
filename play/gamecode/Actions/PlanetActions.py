from .PlanetActionsIndividual import *


async def update_game_event_action_planet(self, name, game_update_string):
    chosen_planet = int(game_update_string[1])
    if self.action_object.player_with_action == self.name_1:
        primary_player = self.p1
        secondary_player = self.p2
    else:
        primary_player = self.p2
        secondary_player = self.p1
    if not self.action_object.action_chosen:
        pass
    elif self.action_object.action_chosen == "Ruined Passages":
        await ruined_passages(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Ambush":
        await ambush(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Theater of War":
        await theater_of_war(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Evangelizing Ships":
        await evangelizing_ships(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Imperial Blockade":
        await imperial_blockade(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Saim-Hann Jetbike":
        await saim_hann_jetbike(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Teleportarium":
        await teleportarium(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Corrupted Teleportarium":
        await corrupted_teleportarium(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Merciless Reclamation":
        await merciless_reclamation(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Decaying Warrior Squad":
        await decaying_warrior_squad(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Exterminatus":
        await exterminatus(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Predation":
        await predation(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Hunter Gargoyles":
        await hunter_gargoyles(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Infernal Gateway":
        await infernal_gateway(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Khymera Den":
        await khymera_den(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Kauyon Strike":
        await kauyon_strike(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Wildrider Squadron":
        await wildrider_squadron(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Shroud Cruiser":
        await shroud_cruiser(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Searchlight":
        await searchlight(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Biomass Extraction":
        await biomass_extraction(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Vivisection":
        await vivisection(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Sacrificial Altar":
        await sacrificial_altar(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Triumvirate of Ynnead":
        await triumvirate_of_ynnead(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "The Orgiastic Feast":
        await the_orgiastic_feast(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Da Workship":
        await da_workship(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Call The Storm":
        await call_the_storm(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Terminator Armour":
        await terminator_armour(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Spore Burst":
        await spore_burst(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Kaerux Erameas":
        await kaerux_erameas(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Bond of Brotherhood":
        await bond_of_brotherhood(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Mechanical Enhancement":
        await mechanical_enhancement(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Ravenwing Escort":
        await ravenwing_escort(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Move Psyker":
        await move_psyker(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Crypt of Saint Camila":
        await crypt_of_saint_camila(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Rapid Assault":
        await rapid_assault(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Killing Field":
        await killing_field(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Extermination":
        await extermination(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Troop Transport":
        await troop_transport(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Blood For The Blood God!":
        await blood_for_the_blood_god(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Vile Laboratory":
        await vile_laboratory(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Empower":
        await empower(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Nesting Chamber":
        await nesting_chamber(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Vanguarding Horror":
        await vanguarding_horror(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Daring Assault":
        await daring_assault(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Guerrilla Tactics":
        await guerrilla_tactics(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Agnok's Shadows":
        await agnoks_shadows(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "The Dawn Blade":
        await the_dawn_blade(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Korporal Snagbrat":
        await korporal_snagbrat(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Indiscriminate Bombing":
        await indiscriminate_bombing(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Kaptin Bluddflagg":
        await kaptin_bluddflagg(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Sivarla Soulbinder":
        await sivarla_soulbinder(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Archon's Palace":
        await archons_palace(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Drudgery":
        await drudgery(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Steed of Slaanesh":
        await steed_of_slaanesh(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Warpstorm":
        await warpstorm(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Core Destabilization":
        await core_destabilization(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Squadron Redeployment":
        await squadron_redeployment(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Mycetic Spores":
        await mycetic_spores(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Anrakyr the Traveller":
        await anrakyr_the_traveller(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Warp Rift":
        await warp_rift(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Ecstatic Seizures":
        await ecstatic_seizures(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Ork Kannon":
        await ork_kannon(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Rapid Evolution Termagant":
        await rapid_evolution_termagant(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Soul Seizure":
        await soul_seizure(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Rain of Mycetic Spores":
        await rain_of_mycetic_spores(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Nurgling Bomb":
        await nurgling_bomb(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Behind Enemy Lines":
        await behind_enemy_lines(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Staging Ground" or self.action_object.action_chosen == "Launch Pads":
        await staging_ground(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Know No Fear":
        await know_no_fear(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Gift of Isha":
        await gift_of_isha(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Smash 'n Bash":
        await smash_n_bash(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Ksi'm'yen Orbital City":
        await ksimyen_orbital_city(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Fungal Turf":
        await fungal_turf(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Dread Command Barge":
        await dread_command_barge(self, name, game_update_string, primary_player, secondary_player, chosen_planet)
    elif self.action_object.action_chosen == "Snotling Attack":
        await snotling_attack(self, name, game_update_string, primary_player, secondary_player, chosen_planet)