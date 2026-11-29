from .HQActionsIndividual import *


async def update_game_event_action_hq(self, name, game_update_string):
    if self.action_object.player_with_action == self.name_1:
        primary_player = self.p1
        secondary_player = self.p2
    else:
        primary_player = self.p2
        secondary_player = self.p1
    if game_update_string[1] == "1":
        player_owning_card = self.p1
    else:
        player_owning_card = self.p2
    planet_pos = -2
    unit_pos = int(game_update_string[2])
    card_chosen = player_owning_card.get_card_given_pos(planet_pos, unit_pos)
    card = card_chosen
    if not self.action_object.action_chosen:
        self.action_object.position_of_actioned_card = (-2, int(game_update_string[2]))
        if int(game_update_string[1]) != int(primary_player.get_number()):
            card = secondary_player.headquarters[self.action_object.position_of_actioned_card[1]]
            if card.get_ability() == "World Engine Beam" and not card.world_engine_enemy:
                card.world_engine_enemy = True
                self.action_object.action_chosen = "World Engine Beam"
                self.choices_available = ["Increase", "Decrease"]
                self.name_player_making_choices = primary_player.name_player
                self.choice_context = "Increase or Decrease (WEB)?"
                self.action_object.misc_target_player = secondary_player.name_player
                self.resolving_search_box = True
        if game_update_string[1] == primary_player.get_number():
            card = primary_player.headquarters[self.action_object.position_of_actioned_card[1]]
            card_chosen = card
            ability = card.get_ability()
            if card.get_has_action_while_in_play():
                if card.get_allowed_phases_while_in_play() == self.phase or \
                        card.get_allowed_phases_while_in_play() == "ALL":
                    if card.get_ability() == "Catachan Outpost":
                        if card.get_ready():
                            self.action_object.action_chosen = "Catachan Outpost"
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Hunter Gargoyles":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability already used.")
                    elif ability == "World Engine Beam" and not card.world_engine_owner:
                        card.world_engine_owner = True
                        self.action_object.action_chosen = "World Engine Beam"
                        self.choices_available = ["Increase", "Decrease"]
                        self.name_player_making_choices = primary_player.name_player
                        self.choice_context = "Increase or Decrease (WEB)?"
                        self.action_object.misc_target_player = primary_player.name_player
                        self.resolving_search_box = True
                    elif ability == "Awakening Cavern":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Mekaniak Repair Krew":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Nazdreg's Flash Gitz":
                        if not card.get_ready():
                            if not card.get_once_per_phase_used():
                                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False, preventable=False)
                                card.set_once_per_phase_used(True)
                                primary_player.ready_given_pos(planet_pos, unit_pos)
                                self.action_cleanup()
                    elif ability == "Slumbering Tomb":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            primary_player.draw_card()
                            primary_player.draw_card()
                            self.action_object.misc_counter = 0
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Holy Crusade":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.misc_counter = 2
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Canoness Vardina":
                        if not card_chosen.bloodied:
                            if not card_chosen.get_once_per_round_used():
                                card_chosen.set_once_per_round_used(True)
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                self.action_object.action_chosen = ability
                                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.misc_counter = 2
                                await self.send_update_message("Place " + str(self.action_object.misc_counter) + " faith tokens.")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Once per round ability used.")
                    elif ability == "Followers of Asuryan":
                        if not card.get_once_per_phase_used():
                            if card.counter > 3:
                                card_chosen.set_once_per_phase_used(True)
                                primary_player.followers_of_asuryan_relevant = True
                                await self.send_update_message("Followers of Asuryan activated!")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Insufficient tokens on Followers of Asuryan.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Munitorum Support":
                        if not card.get_once_per_round_used():
                            if card.attachments:
                                card.set_once_per_round_used(True)
                                self.choices_available = []
                                for i in range(len(card.attachments)):
                                    self.choices_available.append(card.attachments[i].get_name())
                                self.create_choices(
                                    self.choices_available,
                                    general_imaging_format="All"
                                )
                                self.choice_context = "Munitorum Support Take"
                                self.name_player_making_choices = primary_player.name_player
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                self.resolving_search_box = True
                                self.action_object.action_chosen = ""
                                self.mode = "Normal"
                                self.action_object.player_with_action = ""
                    elif ability == "Mycetic Spores":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Big Mek Kagdrak":
                        if not card.get_once_per_round_used():
                            card.set_once_per_round_used(True)
                            await self.send_update_message("Choose target for Big Mek Kagrak.")
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per round ability used.")
                    elif ability == "Evangelizing Ships":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.chosen_first_card = False
                            self.action_object.chosen_second_card = False
                            await self.send_update_message("Please pay 1 faith")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Twisted Laboratory":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Holy Chapel":
                        if card.get_ready():
                            if primary_player.sacrifice_card_in_hq(int(game_update_string[2])):
                                self.action_object.action_chosen = ability
                                self.action_object.misc_counter = 4
                                await self.send_update_message("4 targets left for Holy Chapel")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Reveal The Blade":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ork Kannon":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Smasha Gun Battery":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_cleanup()
                            self.location_of_indirect = "ALL"
                            self.valid_targets_for_indirect = ["Army", "Synapse", "Token", "Warlord"]
                            secondary_player.indirect_damage_applied = 0
                            secondary_player.total_indirect_damage = len(secondary_player.cards)
                            primary_player.indirect_damage_applied = 0
                            primary_player.total_indirect_damage = len(primary_player.cards)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ambush Platform":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Corrupted Teleportarium":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            self.first_card_chosen = False
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Anrakyr the Traveller":
                        if not card.get_once_per_phase_used():
                            self.action_object.action_chosen = ability
                            self.choices_available = ["Own Discard", "Enemy Discard"]
                            self.choice_context = "Anrakyr: Select which discard:"
                            self.name_player_making_choices = primary_player.name_player
                            self.anrakyr_unit_position = -1
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            card.set_once_per_phase_used(True)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Autarch Celachia":
                        if not card.once_per_round_used:
                            if primary_player.spend_resources(1):
                                self.choices_available = ["Area Effect (1)", "Armorbane", "Mobile"]
                                self.choice_context = "Autarch Celachia"
                                if self.phase == "DEPLOY":
                                    self.player_with_deploy_turn = secondary_player.name_player
                                    self.number_with_deploy_turn = secondary_player.number
                                self.name_player_making_choices = primary_player.name_player
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Insufficient resources.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per round ability used.")
                    elif ability == "Brood Chamber":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.misc_target_planet = -1
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Abomination Workshop":
                        primary_player.sacrifice_card_in_hq(unit_pos)
                        self.action_object.misc_counter = primary_player.get_highest_cost_units()
                        self.action_object.chosen_first_card = False
                        self.action_object.action_chosen = ability
                        if self.action_object.misc_counter >= len(primary_player.cards):
                            self.action_object.chosen_first_card = True
                            self.action_object.player_with_action = secondary_player.name_player
                            self.action_object.misc_counter = secondary_player.get_highest_cost_units()
                            if self.action_object.misc_counter >= len(secondary_player.cards):
                                self.action_object.player_with_action = primary_player.name_player
                                self.action_cleanup()
                                await self.send_update_message("Abomination Workshop could not discard any cards. "
                                                               "Did you mean to do that?")
                    elif ability == "Embarked Squads":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Vile Laboratory":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.misc_target_planet = -1
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.chosen_first_card = False
                            self.action_object.chosen_second_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Eternity Gate":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ruined Passages":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            primary_player.sacrifice_card_in_hq(unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Particle Whip":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.misc_counter = 0
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Farseer Tadheris":
                        if not card.get_bloodied():
                            if not primary_player.get_once_per_round_used_given_pos(planet_pos, unit_pos):
                                primary_player.set_once_per_round_used_given_pos(planet_pos, unit_pos, True)
                                primary_player.mulligan_hand()
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Once per round ability used.")
                        else:
                            if not primary_player.get_once_per_game_used_given_pos(planet_pos, unit_pos):
                                primary_player.set_once_per_game_used_given_pos(planet_pos, unit_pos, True)
                                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
                                primary_player.mulligan_hand()
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Once per game ability used.")
                    elif ability == "Wraithbone Armour":
                        if card.get_ready():
                            self.action_object.chosen_first_card = False
                            self.action_object.action_chosen = ability
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Nesting Chamber":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Hunting Grounds":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Castellan Crowe BLOODIED":
                        if not card.get_once_per_game_used():
                            card.set_once_per_game_used(True)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per game ability used.")
                    elif ability == "Supreme Appearance":
                        if card.get_ready():
                            if primary_player.controls_no_ranged_units():
                                card.exhaust_card()
                                primary_player.sacrifice_card_in_hq(int(game_update_string[2]))
                                for i in range(len(primary_player.headquarters)):
                                    if primary_player.check_is_unit_at_pos(-2, i):
                                        if primary_player.get_card_type_given_pos(-2, i) != "Warlord":
                                            primary_player.exhaust_given_pos(-2, i)
                                for i in range(len(secondary_player.headquarters)):
                                    if secondary_player.check_is_unit_at_pos(-2, i):
                                        if secondary_player.get_card_type_given_pos(-2, i) != "Warlord":
                                            secondary_player.exhaust_given_pos(-2, i)
                                for i in range(7):
                                    for j in range(primary_player.count_units_at_planet(i)):
                                        if primary_player.get_card_type_given_pos(i, j) != "Warlord":
                                            primary_player.exhaust_given_pos(i, j)
                                    for j in range(secondary_player.count_units_at_planet(i)):
                                        if secondary_player.get_card_type_given_pos(i, j) != "Warlord":
                                            secondary_player.exhaust_given_pos(i, j, card_effect=True)
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "You control a Ranged unit.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ork Landa":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            if primary_player.discard_top_card_deck():
                                card = primary_player.get_card_top_discard()
                                if card.get_faction() == "Orks" and card.get_cost() % 2 == 1:
                                    await self.send_update_message(
                                        "Ork Landa hit an odd Orks card!"
                                    )
                                    self.queue_special_damage_begins_sound()
                                    self.location_of_indirect = "ALL"
                                    self.valid_targets_for_indirect = ["Army", "Synapse", "Token", "Warlord"]
                                    secondary_player.indirect_damage_applied = 0
                                    secondary_player.total_indirect_damage = card.get_cost()
                                else:
                                    await self.send_update_message(
                                        "Ork Landa missed"
                                    )
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Merciless Reclamation":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.chosen_second_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Throne of Vainglory":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            if primary_player.discard_top_card_deck():
                                card = primary_player.get_card_top_discard()
                                if card.get_cost() > 2:
                                    primary_player.summon_token_at_hq("Cultist", 2)
                                self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Naval Surgeon":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ba'ar Zul's Cleavers":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            primary_player.increase_attack_of_unit_at_pos(-2, unit_pos, 2, "NEXT")
                            primary_player.assign_damage_to_pos(-2, unit_pos, 2, by_enemy_unit=False)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Raging Krootox":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            amount = primary_player.resources
                            primary_player.increase_attack_of_unit_at_pos(-2, unit_pos, amount, "EOP")
                            await self.send_update_message("Raging Krootox gained +" + str(amount) + " ATK.")
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Prey on the Weak":
                        if not primary_player.headquarters[unit_pos].once_per_game_used:
                            primary_player.set_aiming_reticle_in_play(-2, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per game ability used.")
                    elif ability == "Wisdom of the Serpent":
                        if card.get_ready():
                            card.exhaust_card()
                            self.choices_available = ["Warrior", "Psyker"]
                            self.choice_context = "Wisdom of the Serpent trait"
                            self.resolving_search_box = True
                            self.name_player_making_choices = primary_player.name_player
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Kaerux Erameas":
                        if card.get_ready():
                            if self.last_planet_checked_for_battle == -1:
                                primary_player.exhaust_given_pos(-2, unit_pos)
                                self.action_object.action_chosen = "Kaerux Erameas"
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "A battle has already occurred.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Improbable Runt Machine":
                        if not card_chosen.get_once_per_round_used():
                            card_chosen.set_once_per_round_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per round ability used.")
                    elif ability == "Sivarla Soulbinder":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Forward Outpost":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Kairos Fateweaver":
                        final_card_name = ""
                        for i in range(len(primary_player.deck)):
                            card_name = primary_player.deck[i]
                            card = self.preloaded_find_card(card_name)
                            await self.send_update_message("Revealed a " + card_name)
                            if card.get_card_type() == "Army":
                                final_card_name = card_name
                                primary_player.discard_card_from_deck(i)
                                break
                        if final_card_name:
                            og_card = self.preloaded_find_card(final_card_name)
                            primary_player.headquarters[unit_pos].new_armorbane = og_card.armorbane
                            primary_player.headquarters[unit_pos].new_ambush = og_card.ambush
                            primary_player.headquarters[unit_pos].new_mobile = og_card.mobile
                            primary_player.headquarters[unit_pos].new_brutal = og_card.brutal
                            primary_player.headquarters[unit_pos].new_sweep = og_card.sweep
                            primary_player.headquarters[unit_pos].new_area_effect = og_card.area_effect
                            primary_player.headquarters[unit_pos].new_ranged = og_card.ranged
                            primary_player.headquarters[unit_pos].new_limited = og_card.limited
                            primary_player.headquarters[unit_pos].new_lumbering = og_card.lumbering
                            primary_player.headquarters[unit_pos].new_unstoppable = og_card.unstoppable
                            primary_player.headquarters[unit_pos].new_flying = og_card.flying
                            primary_player.headquarters[
                                unit_pos].new_additional_resources_command_struggle = \
                                og_card.additional_resources_command_struggle
                            primary_player.headquarters[unit_pos].new_additional_cards_command_struggle = \
                                og_card.additional_cards_command_struggle
                            primary_player.headquarters[unit_pos].new_ability = final_card_name
                            self.action_cleanup()
                            await self.send_update_message("Kairos Fateweaver gained " +
                                                           final_card_name + "'s text box!")
                        else:
                            await self.send_update_message("Failed to reveal a unit.")
                    elif ability == "Korporal Snagbrat":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.misc_target_choice = ""
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Lekor Blight-Tongue":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Plagueburst Crawler":
                        if not card.get_ready():
                            primary_player.ready_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Kaptin Bluddflagg":
                        if not card.get_once_per_round_used():
                            card.set_once_per_round_used(True)
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per round ability used.")
                    elif ability == "Chaplain Mavros":
                        if primary_player.headquarters[unit_pos].once_per_phase_used is False:
                            primary_player.headquarters[unit_pos].once_per_phase_used = 1
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (-2, unit_pos)
                        elif primary_player.headquarters[unit_pos].once_per_phase_used < 2:
                            primary_player.headquarters[unit_pos].once_per_phase_used += 1
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (-2, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "No more Mavros charges left.")
                    elif ability == "Troop Transport":
                        self.action_object.action_chosen = ability
                        primary_player.sacrifice_card_in_hq(unit_pos)
                    elif ability == "The Nexus of Shadows":
                        if not card.get_once_per_phase_used():
                            if primary_player.spend_resources(2):
                                card.set_once_per_phase_used(True)
                                primary_player.draw_card()
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Insufficient resources.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Crypt of Saint Camila":
                        if not card.get_once_per_phase_used():
                            if card.get_ready():
                                card.exhaust_card()
                                card.set_once_per_phase_used(True)
                                self.action_object.action_chosen = ability
                                self.action_object.chosen_first_card = False
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Card is not ready.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Evolutionary Adaptation":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Smuggler's Den":
                        if card.get_ready():
                            if primary_player.resources > 0:
                                primary_player.spend_resources(1)
                                primary_player.exhaust_given_pos(-2, unit_pos)
                                self.action_object.action_chosen = ability
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Insufficient resources.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Webway Passage":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.misc_target_unit = (-1, -1)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Sacrificial Altar":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Tower of Despair":
                        self.action_object.action_chosen = ability
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    elif ability == "Immortal Legion":
                        if card.get_ready():
                            if secondary_player.warlord_faction == primary_player.enslaved_faction:
                                target_planet = secondary_player.get_planet_of_warlord()
                                if target_planet != -2 and target_planet != -1:
                                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                                    primary_player.move_unit_to_planet(planet_pos, unit_pos, target_planet)
                                    self.action_cleanup()
                                else:
                                    await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                      "Enemy warlord is not at a planet.")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Enslaved faction does not match enemy warlord faction.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Haemonculus Tormentor":
                        if player_owning_card.spend_resources(1):
                            player_owning_card.increase_attack_of_unit_at_pos(planet_pos, unit_pos,
                                                                              2, expiration="EOP")
                            self.action_cleanup()
                            await self.send_update_message("Haemonculus buffed")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Insufficient resources.")
                    elif ability == "Lone Wolf":
                        planet_pos = -2
                        unit_pos = int(game_update_string[2])
                        if card.get_ready():
                            target_planet = secondary_player.get_planet_of_warlord()
                            if target_planet != -2 and target_planet != -1:
                                if not primary_player.check_if_units_present(target_planet):
                                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                                    primary_player.move_unit_to_planet(planet_pos, unit_pos, target_planet)
                                    self.action_cleanup()
                                else:
                                    await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                      "You control units at the same planet as the enemy warlord.")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Enemy warlord is not at a planet.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Pathfinder Shi Or'es":
                        if not card.get_once_per_phase_used():
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            self.action_object.position_of_actioned_card = (-2, int(game_update_string[2]))
                            card_chosen.set_once_per_phase_used(True)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Jungle Trench":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.jungle_trench_count += 1
                            await self.send_update_message("Jungle Trenches active: " + str(self.jungle_trench_count))
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Garden of Solitude":
                        if card.get_ready() and primary_player.deck:
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.choices_available = ["Leave on top: " + primary_player.deck[0],
                                                      "Put on bottom: " + primary_player.deck[0]]
                            self.choice_context = "Garden of Solitude"
                            self.name_player_making_choices = primary_player.name_player
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Fungal Turf":
                        primary_player.sacrifice_card_in_hq(unit_pos)
                        self.action_object.action_chosen = ability
                        self.action_object.misc_counter = primary_player.get_highest_cost_units()
                        await self.send_update_message(str(self.action_object.misc_counter) + " Snotlings left to place.")
                        if self.action_object.misc_counter < 1:
                            await self.send_update_message("Highest cost 0; no Snotlings for you.")
                    elif ability == "Hallow Librarium":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "The Black Rage":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Uncontrollable Rioters":
                        if not card_chosen.get_once_per_round_used():
                            card_chosen.set_once_per_round_used(True)
                            self.take_control_of_card(secondary_player, primary_player, planet_pos, unit_pos)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per round ability used.")
                    elif ability == "Urien's Oubliette":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.action_chosen = ability
                            self.action_object.position_of_actioned_card = (-2, int(game_update_string[2]))
                            self.choices_available = ["Discard", "Draw"]
                            self.choice_context = "Urien's Oubliette"
                            self.name_player_making_choices = primary_player.name_player
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Twisted Wracks":
                        self.action_object.action_chosen = ability
                        player_owning_card.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                        self.action_object.position_of_actioned_card = (-2, unit_pos)
                    elif ability == "Ammo Depot":
                        if card.get_ready():
                            if len(primary_player.cards) < 4:
                                primary_player.exhaust_given_pos(-2, unit_pos)
                                primary_player.draw_card()
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "You have too many cards.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Staging Ground":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Convincing Cutouts":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Launch Pads":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "The Glovodan Eagle":
                        primary_player.return_card_to_hand(-2, unit_pos)
                        self.action_cleanup()
                    elif ability == "Zodiac's Fury":
                        if card.get_ready():
                            if primary_player.get_planet_of_warlord() > -1:
                                primary_player.exhaust_given_pos(-2, unit_pos)
                                self.action_object.action_chosen = ability
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability", 
                                                                  "Warlord is not present at a planet.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Shroud Cruiser":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Clearcut Refuge":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Dark Angels Cruiser":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Da Workship":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Repair Bay":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Etekh the Awakener":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            self.choices_available = self.all_traits
                            self.choice_context = "Choose trait: (EtA)"
                            self.name_player_making_choices = primary_player.name_player
                            self.resolving_search_box = True
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Imotekh the Stormlord":
                        if not card.get_once_per_phase_used():
                            if not card.bloodied:
                                card.set_once_per_phase_used(True)
                                self.action_object.action_chosen = ability
                                self.action_object.chosen_first_card = False
                                self.action_object.misc_target_player = ""
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Once per phase ability used.")
                    elif ability == "Starblaze's Outpost":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.misc_target_planet = -1
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.misc_counter = -1
                            primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "The Wolf Within":
                        if primary_player.sacrifice_card_in_hq(unit_pos):
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.misc_counter = 0
                            self.action_object.misc_counter_2 = 0
                            self.action_object.action_chosen = ability
                    elif ability == "Kraktoof Hall":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.chosen_second_card = False
                            self.action_object.misc_target_planet = -1
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Killing Field":
                        if card.get_ready():
                            card.exhaust_card()
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Cathedral of Saint Camila":
                        if card.get_ready():
                            if not card.get_once_per_phase_used():
                                card.set_once_per_phase_used(True)
                                self.action_object.action_chosen = ability
                                primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                                self.action_object.misc_counter = [False, False, False, False, False, False, False]
                                for i in range(7):
                                    if self.get_green_icon(i):
                                        self.action_object.misc_counter[i] = True
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "Once per phase ability used.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Vaulting Harlequin":
                        if primary_player.get_ready_given_pos(-2, int(game_update_string[2])):
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            primary_player.headquarters[int(game_update_string[2])].flying_eop = True
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ksi'm'yen Orbital City":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.chosen_first_card = False
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Inquisitorial Fortress":
                        if card.get_ready():
                            if primary_player.sacrifice_card_in_hq(int(game_update_string[2])):
                                self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Aun'shi's Sanctum":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(-2, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Master Program":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.misc_target_planet = -1
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Death Korps Engineers":
                        self.action_object.action_chosen = ability
                        player_owning_card.sacrifice_card_in_play(-2, unit_pos)
                    elif ability == "Imperial Bastion":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Teleportarium":
                        if card.get_ready():
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.misc_target_unit = (-1, -1)
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Craftworld Gate":
                        if card.get_ready():
                            self.action_object.action_chosen = "Craftworld Gate"
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Khymera Den":
                        if card.get_ready():
                            self.action_object.action_chosen = "Khymera Den"
                            primary_player.reset_all_aiming_reticles_play_hq()
                            primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                            primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            self.action_object.misc_counter = 0
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
                    elif ability == "Ravenous Flesh Hounds":
                        self.action_object.action_chosen = ability
                        primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                    elif ability == "Ancient Keeper of Secrets":
                        self.action_object.action_chosen = ability
                        primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                    elif card.get_ability() == "Tellyporta Pad":
                        if card.get_ready():
                            if self.planets_in_play_array[self.round_number]:
                                self.action_object.action_chosen = "Tellyporta Pad"
                                primary_player.set_aiming_reticle_in_play(-2, int(game_update_string[2]), "blue")
                                primary_player.exhaust_given_pos(-2, int(game_update_string[2]))
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                                  "First planet is not in play.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Card is not ready.")
    elif self.action_object.action_chosen == "Ambush":
        await ambush(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Pact of the Haemonculi":
        await pact_of_the_haemonculi(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Painboy Surjery":
        await painboy_surjery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Webway Passage":
        await webway_passage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lost in the Webway Harlequin":
        await lost_in_the_webway_harlequin(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lost in the Webway Opponent":
        await lost_in_the_webway_opponent(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "World Engine Beam":
        await world_engine_beam(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Siege Masters":
        await the_siege_masters(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Evolutionary Adaptation":
        await evolutionary_adaptation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Forward Outpost":
        await forward_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Black Rage":
        await the_black_rage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Imotekh the Stormlord":
        await imotekh_the_stormlord(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Final Expiration":
        await final_expiration(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Clearcut Refuge":
        await clearcut_refuge(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Holy Crusade":
        await holy_crusade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Canoness Vardina":
        await canoness_vardina(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Particle Whip":
        await particle_whip(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Boast of Strength":
        await boast_of_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Force Reallocation":
        await force_reallocation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Plagueburst Crawler":
        await plagueburst_crawler(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Prey on the Weak":
        await prey_on_the_weak(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Despise":
        await despise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Fetid Haze":
        await fetid_haze(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Know No Fear":
        await know_no_fear(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "To Arms!":
        await to_arms(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Zodiac's Fury":
        await zodiacs_fury(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Nemesis Daemonhammer":
        await nemesis_daemonhammer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Doombolt":
        await doombolt(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Big Mek Kagdrak":
        await big_mek_kagdrak(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Power from Pain":
        await power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "A Thousand Cuts":
        await a_thousand_cuts(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Keep Firing!":
        await keep_firing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Missile Pod":
        await missile_pod(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lekor Blight-Tongue":
        await lekor_blight_tongue(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Evangelizing Ships":
        await evangelizing_ships(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lethal Toxin Sacs":
        await lethal_toxin_sacs(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Tzeentch's Firestorm":
        await tzeentchs_firestorm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Castellan Crowe BLOODIED":
        await castellan_crowe_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Even the Odds":
        await even_the_odds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Wolf Within":
        await the_wolf_within(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Overrun":
        await overrun(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Reveal The Blade":
        await reveal_the_blade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Improbable Runt Machine":
        await improbable_runt_machine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Overrun Rout":
        await overrun_rout(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Naval Surgeon":
        await naval_surgeon(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hate":
        await hate(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Kaptin Bluddflagg":
        await kaptin_bluddflagg(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Imperial Bastion":
        await imperial_bastion(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Memories of Fallen Comrades":
        await memories_of_fallen_comrades(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Twisted Laboratory":
        await twisted_laboratory(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mob Up!":
        await mob_up(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Squiggify":
        await squiggify(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Cenobyte Servitor":
        await cenobyte_servitor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Warpstorm":
        await warpstorm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Calculated Strike":
        await calculated_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Master Program":
        await master_program(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "For the Tau'va":
        await for_the_tauva(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Command-link Drone":
        await command_link_drone(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mekaniak Repair Krew":
        await mekaniak_repair_krew(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "+1 ATK Warrior":
        await plus_1_atk_warrior(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Holy Chapel":
        await holy_chapel(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Subdual":
        await subdual(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Awakening Cavern":
        await awakening_cavern(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hunting Grounds":
        await hunting_grounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Dark Cunning":
        await dark_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ksi'm'yen Orbital City":
        await ksimyen_orbital_city(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Clogged with Corpses":
        await clogged_with_corpses(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Whirling Death":
        await whirling_death(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Piercing Wail":
        await piercing_wail(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ferocious Strength":
        await ferocious_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Alluring Daemonette":
        await alluring_daemonette(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Unending Barrage":
        await unending_barrage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Embarked Squads":
        await embarked_squads(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Omnissiah's Blessing":
        await omnissiahs_blessing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Saint Celestine":
        await saint_celestine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Death Korps Engineers":
        await death_korps_engineers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Everlasting Rage":
        await everlasting_rage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Sivarla Soulbinder":
        await sivarla_soulbinder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Tower of Despair":
        await tower_of_despair(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Craftworld Gate":
        await craftworld_gate(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Reanimation Protocol":
        await reanimation_protocol(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ethereal Wisdom":
        await ethereal_wisdom(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Kauyon Strike":
        await kauyon_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Khymera Den":
        await khymera_den(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ravenous Flesh Hounds":
        await ravenous_flesh_hounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Repent!":
        await repent(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ancient Keeper of Secrets":
        await ancient_keeper_of_secrets(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Squadron Redeployment":
        await squadron_redeployment(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mycetic Spores":
        await mycetic_spores(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Deception":
        await deception(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Catachan Outpost":
        await catachan_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Squig Bombin'":
        await squig_bombin(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Supply Line Incursion":
        await supply_line_incursion(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Consumed by the Kindred":
        await consumed_by_the_kindred(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ambush Platform":
        await ambush_platform(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Tellyporta Pad":
        await tellyporta_pad(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)