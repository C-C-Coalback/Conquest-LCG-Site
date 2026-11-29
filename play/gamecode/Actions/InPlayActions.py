from .InPlayActionsIndividual import *


async def update_game_event_action_in_play(self, name, game_update_string):
    if name == self.name_1:
        primary_player = self.p1
        secondary_player = self.p2
    else:
        primary_player = self.p2
        secondary_player = self.p1
    planet_pos = int(game_update_string[2])
    unit_pos = int(game_update_string[3])
    if game_update_string[1] == "1":
        player_owning_card = self.p1
    else:
        player_owning_card = self.p2
    card_chosen = player_owning_card.get_card_given_pos(planet_pos, unit_pos)
    card = card_chosen
    if not self.action_object.action_chosen:
        print("action not chosen")
        if card_chosen.get_has_action_while_in_play():
            if card_chosen.get_allowed_phases_while_in_play() == self.phase or \
                    card_chosen.get_allowed_phases_while_in_play() == "ALL" or card_chosen.get_ability() == "Cardback":
                print("reached new in play unit action")
                ability = card_chosen.get_ability(bloodied_relevant=True)
                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                if player_owning_card.name_player != name:
                    if ability == "Sslyth Mercenary":
                        if primary_player.spend_resources(2):
                            self.take_control_of_card(primary_player, secondary_player, planet_pos, unit_pos)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Insufficient resources.")
                if player_owning_card.name_player == name:
                    if ability == "Haemonculus Tormentor":
                        if player_owning_card.spend_resources(1):
                            player_owning_card.increase_attack_of_unit_at_pos(planet_pos, unit_pos,
                                                                              2, expiration="EOP")
                            self.mask_jain_zar_check_actions(primary_player, secondary_player)
                            self.action_cleanup()
                            await self.send_update_message("Haemonculus buffed")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Insufficient resources.")
                    elif ability == "Virulent Spore Sacs":
                        self.queue_special_damage_begins_sound()
                        player_owning_card.sacrifice_card_in_play(planet_pos, unit_pos)
                        self.infest_planet(planet_pos, player_owning_card)
                        for i in range(secondary_player.count_units_at_planet(planet_pos)):
                            secondary_player.assign_damage_to_pos(planet_pos, i, 1, shadow_field_possible=True,
                                                                  rickety_warbuggy=True)
                        self.action_cleanup()
                    elif ability == "The Glovodan Eagle":
                        primary_player.return_card_to_hand(planet_pos, unit_pos)
                        self.action_cleanup()
                    elif ability == "Captain Markis":
                        if self.apoka:
                            if not card_chosen.get_once_per_round_used():
                                self.action_object.misc_target_planet = planet_pos
                                card_chosen.set_once_per_round_used(True)
                                self.action_object.action_chosen = ability
                                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                self.action_object.chosen_second_card = False
                                self.action_object.chosen_first_card = False
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Once per round ability used.")
                        elif not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.misc_target_planet = planet_pos
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.chosen_second_card = False
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Air Caste Courier":
                        if card_chosen.get_ready():
                            player_owning_card.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.chosen_second_card = False
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Big Mek Kagdrak":
                        if not card.get_once_per_round_used():
                            card.set_once_per_round_used(True)
                            await self.send_update_message("Choose target for Big Mek Kagrak.")
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Big Mek Kagdrak BLOODIED":
                        if not card.get_once_per_game_used():
                            card.set_once_per_game_used(True)
                            await self.send_update_message("Choose target for Big Mek Kagrak.")
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per game ability used.")
                    elif ability == "Wildrider Squadron":
                        if not card_chosen.get_once_per_phase_used():
                            if player_owning_card.name_player == name:
                                self.action_object.action_chosen = ability
                                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Canoness Vardina":
                        if not card_chosen.get_once_per_round_used():
                            card_chosen.set_once_per_round_used(True)
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.misc_counter = 2
                            if secondary_player.check_for_warlord(planet_pos, True, primary_player.name_player):
                                self.action_object.misc_counter = 3
                            await self.send_update_message("Place " + str(self.action_object.misc_counter) + " faith tokens.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Canoness Vardina BLOODIED":
                        if not card_chosen.get_once_per_game_used():
                            card_chosen.set_once_per_game_used(True)
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.misc_counter = 2
                            await self.send_update_message("Place " + str(self.action_object.misc_counter) + " faith tokens.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per game ability used.")
                    elif ability == "Vaulting Harlequin":
                        if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            primary_player.get_card_given_pos(planet_pos, unit_pos).flying_eop = True
                            self.mask_jain_zar_check_actions(primary_player, secondary_player)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Boss Zugnog":
                        if not card_chosen.get_once_per_phase_used():
                            if self.planets_in_play_array[self.round_number]:
                                card_chosen.set_once_per_phase_used(True)
                                self.action_object.action_chosen = ability
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.misc_target_planet = planet_pos
                                self.action_object.misc_counter = 0
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "First planet is not in play.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Hunter Gargoyles":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Castellan Crowe BLOODIED":
                        if not card_chosen.get_once_per_game_used():
                            card_chosen.set_once_per_game_used(True)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per game ability used.")
                    elif ability == "Torquemada Coteaz":
                        if not card_chosen.misc_ability_used:
                            card_chosen.misc_ability_used = True
                            self.action_object.action_chosen = ability
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Torquemada Coteaz ability already used this attack.")
                    elif ability == "Canoptek Spyder":
                        if not card_chosen.once_per_combat_round_used:
                            if planet_pos == self.last_planet_checked_for_battle and self.check_if_battle_taking_place():
                                card_chosen.once_per_combat_round_used = True
                                self.action_object.action_chosen = ability
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per combat round ability used.")
                    elif ability == "Mandragoran Immortals":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Autarch Celachia":
                        if not card_chosen.once_per_round_used:
                            if primary_player.spend_resources(1):
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                if self.phase == "DEPLOY":
                                    self.player_with_deploy_turn = secondary_player.name_player
                                    self.number_with_deploy_turn = secondary_player.number
                                self.choices_available = ["Area Effect (1)", "Armorbane", "Mobile"]
                                self.choice_context = "Autarch Celachia"
                                self.name_player_making_choices = primary_player.name_player
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Insufficient resources.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Immortal Legion":
                        if card_chosen.get_ready():
                            if secondary_player.warlord_faction == primary_player.enslaved_faction:
                                target_planet = secondary_player.get_planet_of_warlord()
                                if target_planet != -2 and target_planet != -1:
                                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                                    primary_player.move_unit_to_planet(planet_pos, unit_pos, target_planet)
                                    self.action_cleanup()
                                else:
                                    await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                      "Enemy warlord is not at a planet.")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Enslaved faction does not match faction of enemy warlord.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Lone Wolf":
                        if card_chosen.get_ready():
                            target_planet = secondary_player.get_planet_of_warlord()
                            if target_planet != -2 and target_planet != -1:
                                if not primary_player.check_if_units_present(planet_pos):
                                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                                    primary_player.move_unit_to_planet(planet_pos, unit_pos, target_planet)
                                    self.action_cleanup()
                                else:
                                    await self.send_mistarget_message(primary_player.name_player,
                                                                      "Cannot Trigger Ability",
                                                                      "You control units at the same planet as the enemy warlord.")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Enemy warlord is not at a planet.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Pattern IX Immolator":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.misc_counter = secondary_player.command_struggles_won_this_phase - 1
                            if self.action_object.misc_counter < 1:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Opponent did not win enough command struggles for Pattern IX Immolator to do anything.")
                                self.action_cleanup()
                            else:
                                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                                self.action_object.misc_misc = []
                                self.action_object.action_chosen = ability
                                self.action_object.chosen_first_card = False
                                await self.send_update_message("Deal " + str(self.action_object.misc_counter) + " damage first.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "The Emperor's Champion":
                        if not card_chosen.once_per_combat_round_used:
                            card_chosen.once_per_combat_round_used = True
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per combat round ability used.")
                    elif ability == "Ba'ar Zul's Cleavers":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 2, "NEXT")
                            primary_player.assign_damage_to_pos(planet_pos, unit_pos, 2, by_enemy_unit=False)
                            self.mask_jain_zar_check_actions(primary_player, secondary_player)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Agnok's Shadows":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.action_object.misc_target_planet = planet_pos
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Ravenwing Escort":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.misc_target_planet = planet_pos
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Dread Monolith":
                        if not card_chosen.once_per_round_used:
                            primary_player.get_card_given_pos(planet_pos, unit_pos).set_once_per_round_used(True)
                            self.action_object.action_chosen = ability
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            cards_discard = []
                            for _ in range(3):
                                if primary_player.discard_top_card_deck():
                                    last_element = len(primary_player.discard) - 1
                                    cards_discard.append(primary_player.discard[last_element])
                            self.choices_available = []
                            for i in range(len(cards_discard)):
                                card = self.preloaded_find_card(cards_discard[i])
                                if card.get_is_unit() and card.get_faction() == "Necrons":
                                    if not card.check_for_a_trait("Vehicle", primary_player.etekh_trait):
                                        self.choices_available.append(card.get_name())
                            if self.choices_available:
                                self.create_choices(
                                    self.choices_available,
                                    general_imaging_format="All"
                                )
                                primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.choice_context = "Target Dread Monolith:"
                                self.resolving_search_box = True
                                self.name_player_making_choices = primary_player.name_player
                            else:
                                await self.send_update_message(
                                    "No valid targets for Dread Monolith; better luck next time!"
                                )
                                self.mask_jain_zar_check_actions(primary_player, secondary_player)
                                self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Pathfinder Shi Or'es":
                        if not card_chosen.get_once_per_phase_used():
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            card_chosen.set_once_per_phase_used(True)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Twisted Wracks":
                        self.action_object.action_chosen = ability
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                    elif ability == "Ravenous Horror":
                        if not primary_player.get_once_per_round_used_given_pos(planet_pos, unit_pos):
                            primary_player.set_once_per_round_used_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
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
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_armorbane = og_card.armorbane
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_ambush = og_card.ambush
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_mobile = og_card.mobile
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_brutal = og_card.brutal
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_sweep = og_card.sweep
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_area_effect = og_card.area_effect
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_ranged = og_card.ranged
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_limited = og_card.limited
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_lumbering = og_card.lumbering
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_unstoppable = og_card.unstoppable
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_flying = og_card.flying
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_additional_resources_command_struggle = og_card.additional_resources_command_struggle
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_additional_cards_command_struggle = og_card.additional_cards_command_struggle
                            primary_player.get_card_given_pos(planet_pos, unit_pos).new_ability = final_card_name
                            self.action_cleanup()
                            await self.send_update_message("Kairos Fateweaver gained " + final_card_name + "'s text box!")
                        else:
                            await self.send_update_message("Failed to reveal a unit.")
                    elif ability == "Rotten Plaguebearers":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Broadside Shas'vre":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.misc_counter = primary_player.get_attack_given_pos(planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Seekers of Slaanesh":
                        self.action_object.action_chosen = ability
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        self.action_object.misc_target_planet = planet_pos
                    elif ability == "Inexperienced Weirdboy":
                        if not card_chosen.once_per_combat_round_used:
                            if planet_pos == self.last_planet_checked_for_battle and self.check_if_battle_taking_place():
                                card_chosen.once_per_combat_round_used = True
                                self.action_object.action_chosen = ability
                                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                                self.action_object.misc_target_planet = planet_pos
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per combat round ability used.")
                    elif ability == "Aun'Len BLOODIED":
                        if self.planet_array[planet_pos] != "Jaricho" and \
                                (self.planet_array[
                                     planet_pos] != "Nectavus XI" or self.resolve_remaining_cs_after_reactions):
                            if not primary_player.get_once_per_game_used_given_pos(planet_pos, unit_pos):
                                primary_player.set_once_per_game_used_given_pos(planet_pos, unit_pos, True)
                                self.action_cleanup()
                                self.need_to_resolve_battle_ability = True
                                self.resolving_search_box = True
                                self.battle_ability_to_resolve = self.get_planet_ability_given_pos(planet_pos)
                                self.player_resolving_battle_ability = primary_player.name_player
                                self.number_resolving_battle_ability = primary_player.number
                                self.choices_available = ["Yes", "No"]
                                self.choice_context = "Resolve Battle Ability?"
                                self.name_player_making_choices = primary_player.name_player
                                self.tense_negotiations_active = True
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Once per game ability used.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Aun'Len cannot trigger that planet.")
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
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per pahse ability used.")
                    elif ability == "Raging Krootox":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            amount = primary_player.resources
                            primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, amount, "EOP")
                            await self.send_update_message("Raging Krootox gained +" + str(amount) + " ATK.")
                            self.mask_jain_zar_check_actions(primary_player, secondary_player)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Dread Command Barge":
                        self.action_object.action_chosen = ability
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        self.action_object.chosen_first_card = False
                    elif ability == "Pinning Razorback":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Alluring Daemonette":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Da 'Eavy":
                        primary_player.retreat_unit(planet_pos, unit_pos)
                        self.action_cleanup()
                    elif ability == "Mekaniak Repair Krew":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Veteran Brother Maxos":
                        self.action_object.action_chosen = ability
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                        self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                    elif ability == "Death Korps Engineers":
                        self.action_object.action_chosen = ability
                        player_owning_card.sacrifice_card_in_play(planet_pos, unit_pos)
                    elif ability == "Imotekh the Stormlord":
                        if not card_chosen.get_once_per_phase_used():
                            if not card_chosen.bloodied:
                                card_chosen.set_once_per_phase_used(True)
                                self.action_object.action_chosen = ability
                                self.action_object.chosen_first_card = False
                                self.action_object.misc_target_player = ""
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Chaplain Mavros":
                        if primary_player.get_card_given_pos(planet_pos, unit_pos).once_per_phase_used is False:
                            primary_player.get_card_given_pos(planet_pos, unit_pos).once_per_phase_used = 1
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        elif primary_player.get_card_given_pos(planet_pos, unit_pos).once_per_phase_used < 2:
                            primary_player.get_card_given_pos(planet_pos, unit_pos).once_per_phase_used += 1
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Mavros is out of charges.")
                    elif ability == "Zarathur's Flamers":
                        self.action_object.action_chosen = ability
                        primary_player.sacrifice_card_in_play(planet_pos, unit_pos)
                    elif ability == "Peacekeeper Drone":
                        if not primary_player.get_once_per_phase_used_given_pos(planet_pos, unit_pos):
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            primary_player.set_once_per_phase_used_given_pos(planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Saint Celestine":
                        if not card_chosen.get_once_per_phase_used():
                            if not card_chosen.bloodied:
                                card_chosen.set_once_per_phase_used(True)
                                self.action_object.action_chosen = ability
                                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                                self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Ravenous Flesh Hounds":
                        self.action_object.action_chosen = ability
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                    elif ability == "Conjuring Warmaster":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Sivarla Soulbinder":
                        if not card.get_once_per_phase_used():
                            card.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            self.action_object.misc_target_unit = (-1, -1)
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Uncontrollable Rioters":
                        if not card_chosen.get_once_per_round_used():
                            card_chosen.set_once_per_round_used(True)
                            self.take_control_of_card(secondary_player, primary_player, planet_pos, unit_pos)
                            self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Replicating Scarabs":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                    elif ability == "Vanguarding Horror":
                        if card_chosen.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            self.action_object.misc_target_planet = planet_pos
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Lekor Blight-Tongue":
                        if card.get_ready():
                            primary_player.exhaust_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Plagueburst Crawler":
                        if not card.get_ready():
                            primary_player.ready_given_pos(planet_pos, unit_pos)
                            self.action_object.action_chosen = ability
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Card is not ready.")
                    elif ability == "Improbable Runt Machine":
                        if not card_chosen.get_once_per_round_used():
                            card_chosen.set_once_per_round_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Kaptin Bluddflagg":
                        if not card.get_once_per_round_used():
                            card.set_once_per_round_used(True)
                            self.action_object.action_chosen = ability
                            self.action_object.chosen_first_card = False
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Ireful Vanguard":
                        if not card.get_once_per_round_used():
                            if secondary_player.won_command_struggles_planets_round[planet_pos]:
                                card.set_once_per_round_used(True)
                                self.action_object.action_chosen = ability
                                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Opponent did not win a command struggle at that planet.")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per rond ability used.")
                    elif ability == "Cardback":
                        if card_chosen.actually_a_deepstrike:
                            actual_ability = card_chosen.deepstrike_card_name
                            if actual_ability == "Patient Infiltrator":
                                ds_value = primary_player.get_deepstrike_value_given_pos(planet_pos, unit_pos,
                                                                                         in_play_card=True)
                                if primary_player.spend_resources(ds_value):
                                    primary_player.deepstrike_unit(planet_pos, unit_pos, in_play_card=True)
                                    self.action_cleanup()
                            elif actual_ability == "XV25 Stealth Squad" or actual_ability == "Deathleaper":
                                ds_value = primary_player.get_deepstrike_value_given_pos(planet_pos, unit_pos,
                                                                                         in_play_card=True)
                                if primary_player.spend_resources(ds_value):
                                    primary_player.deepstrike_unit(planet_pos, unit_pos, in_play_card=True)
                                    self.action_cleanup()
                    elif ability == "Farseer Tadheris":
                        if not card.get_bloodied():
                            if not primary_player.get_once_per_round_used_given_pos(planet_pos, unit_pos):
                                primary_player.set_once_per_round_used_given_pos(planet_pos, unit_pos, True)
                                primary_player.mulligan_hand()
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Once per round ability used.")
                        else:
                            if not primary_player.get_once_per_game_used_given_pos(planet_pos, unit_pos):
                                primary_player.set_once_per_game_used_given_pos(planet_pos, unit_pos, True)
                                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
                                primary_player.mulligan_hand()
                                self.action_cleanup()
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Once per game ability used.")
                    elif ability == "Slave-powered Wagons":
                        if not card_chosen.get_once_per_round_used():
                            card_chosen.set_once_per_round_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per round ability used.")
                    elif ability == "Evangelizing Ships":
                        if not card_chosen.get_once_per_phase_used():
                            card_chosen.set_once_per_phase_used(True)
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.chosen_first_card = False
                            self.action_object.chosen_second_card = False
                            await self.send_update_message("Please pay 1 faith")
                    elif ability == "Techmarine Aspirant":
                        if primary_player.resources > 0:
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                            self.action_object.misc_target_planet = planet_pos
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Insufficient resources.")
                    elif ability == "Keening Maleceptor":
                        if not primary_player.get_once_per_phase_used_given_pos(planet_pos, unit_pos):
                            if self.infested_planets[planet_pos] and self.planet_array[planet_pos] != "Jaricho":
                                self.infested_planets[planet_pos] = False
                                primary_player.set_once_per_phase_used_given_pos(planet_pos, unit_pos, True)
                                self.mask_jain_zar_check_actions(primary_player, secondary_player)
                                self.action_cleanup()
                                self.need_to_resolve_battle_ability = True
                                self.battle_ability_to_resolve = self.get_planet_ability_given_pos(planet_pos)
                                self.player_resolving_battle_ability = primary_player.name_player
                                self.number_resolving_battle_ability = str(primary_player.number)
                                self.choices_available = ["Yes", "No"]
                                self.choice_context = "Resolve Battle Ability?"
                                self.name_player_making_choices = primary_player.name_player
                                self.tense_negotiations_active = True
                            else:
                                await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                                  "Planet not infested (or is Jaricho).")
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
                    elif ability == "Talyesin's Warlocks":
                        if not primary_player.get_card_given_pos(planet_pos, unit_pos).once_per_combat_round_used:
                            self.action_object.action_chosen = ability
                            primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                            primary_player.get_card_given_pos(planet_pos, unit_pos).once_per_combat_round_used = True
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per combat round ability used.")
                    elif ability == "Ancient Keeper of Secrets":
                        if player_owning_card.name_player == name:
                            self.action_object.action_chosen = ability
                            player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                            self.action_object.position_of_actioned_card = (planet_pos, unit_pos)
                    elif ability == "Nazdreg's Flash Gitz":
                        if not card_chosen.get_once_per_phase_used():
                            if player_owning_card.name_player == name:
                                if not card_chosen.get_ready():
                                    player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 1,
                                                                            by_enemy_unit=False)
                                    player_owning_card.ready_given_pos(planet_pos, unit_pos)
                                    card_chosen.set_once_per_phase_used(True)
                                    self.mask_jain_zar_check_actions(primary_player, secondary_player)
                                    self.action_cleanup()
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot Trigger Ability",
                                                              "Once per phase ability used.")
    elif self.action_object.action_chosen == "Twisted Laboratory":
        await twisted_laboratory(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ravenwing Escort":
        await ravenwing_escort(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Crown of Control":
        await crown_of_control(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Agnok's Shadows":
        await agnoks_shadows(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Evolutionary Adaptation":
        await evolutionary_adaptation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Behind Enemy Lines":
        await behind_enemy_lines(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mont'ka Strike":
        await montka_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Saim-Hann Jetbike":
        await saim_hann_jetbike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Fetid Haze":
        await fetid_haze(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Vile Laboratory":
        await vile_laboratory(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Inquisitorial Fortress":
        await inquisitorial_fortress(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hate":
        await hate(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Imotekh the Stormlord":
        await imotekh_the_stormlord(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Iridescent Wand":
        await iridescent_wand(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Torturer of Worlds":
        await torturer_of_worlds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Canoptek Spyder":
        await canoptek_spyder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Inexperienced Weirdboy":
        await inexperienced_weirdboy(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Test of Faith":
        await test_of_faith(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Strength of the Enemy":
        await the_strength_of_the_enemy(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Air Caste Courier":
        await air_caste_courier(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Pact of the Haemonculi":
        await pact_of_the_haemonculi(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Even the Odds":
        await even_the_odds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Boss Zugnog":
        await boss_zugnog(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Particle Whip":
        await particle_whip(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Doombolt":
        await doombolt(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Final Expiration":
        await final_expiration(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Tower of Despair":
        await tower_of_despair(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Searing Brand":
        await searing_brand(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Torquemada Coteaz":
        await torquemada_coteaz(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "A Thousand Cuts":
        await a_thousand_cuts(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Power from Pain":
        await power_from_pain(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Overrun":
        await overrun(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Overrun Rout":
        await overrun_rout(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Improbable Runt Machine":
        await improbable_runt_machine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Keep Firing!":
        await keep_firing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Tzeentch's Firestorm":
        await tzeentchs_firestorm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Consumption":
        await consumption(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Pattern IX Immolator":
        await pattern_ix_immolator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mandragoran Immortals":
        await mandragoran_immortals(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Calculated Strike":
        await calculated_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Alluring Daemonette":
        await alluring_daemonette(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Canoness Vardina":
        await canoness_vardina(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Holy Crusade":
        await holy_crusade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Canoness Vardina BLOODIED":
        await canoness_vardina_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Embarked Squads":
        await embarked_squads(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Piercing Wail":
        await piercing_wail(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Command-link Drone":
        await command_link_drone(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Reanimation Protocol":
        await reanimation_protocol(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Slave-powered Wagons":
        await slave_powered_wagons(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Preemptive Barrage":
        await preemptive_barrage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Gauss Flayer":
        await gauss_flayer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Counteroffensive":
        await counteroffensive(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ambush":
        await ambush(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Cenobyte Servitor":
        await cenobyte_servitor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Prey on the Weak":
        await prey_on_the_weak(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Replicating Scarabs":
        await replicating_scarabs(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Soul Furnace":
        await soul_furnace(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Zodiac's Fury":
        await zodiacs_fury(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Nemesis Daemonhammer":
        await nemesis_daemonhammer(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Korporal Snagbrat":
        await korporal_snagbrat(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Rotten Plaguebearers":
        await rotten_plaguebearers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Broadside Shas'vre":
        await broadside_shasvre(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Conjuring Warmaster":
        await conjuring_warmaster(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ravenous Horror":
        await ravenous_horror(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Boast of Strength":
        await boast_of_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Guided Fire":
        await guided_fire(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Imperial Bastion":
        await imperial_bastion(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Indiscriminate Bombing":
        await indiscriminate_bombing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Kraktoof Hall":
        await kraktoof_hall(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Nurgling Bomb":
        await nurgling_bomb(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Summary Execution":
        await summary_execution(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ireful Vanguard":
        await ireful_vanguard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Master Program":
        await master_program(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hyperphase Sword":
        await hyperphase_sword(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Breach and Clear":
        await breach_and_clear(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Sivarla Soulbinder":
        await sivarla_soulbinder(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "For the Tau'va":
        await for_the_tauva(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Reveal The Blade":
        await reveal_the_blade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Everlasting Rage":
        await everlasting_rage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Plagueburst Crawler":
        await plagueburst_crawler(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lekor Blight-Tongue":
        await lekor_blight_tongue(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Forward Outpost":
        await forward_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Guerrilla Tactics Move":
        await guerrilla_tactics_move(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Wraithbone Armour":
        await wraithbone_armour(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Breach and Clear 2":
        await breach_and_clear_2(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Suppressive Fire":
        await suppressive_fire(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Castellan Crowe BLOODIED":
        await castellan_crowe_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Black Rage":
        await the_black_rage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Call The Storm":
        await call_the_storm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Captain Markis":
        await captain_markis(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Awakening Cavern":
        await awakening_cavern(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Dark Cunning":
        await dark_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Aun'shi's Sanctum":
        await aunshis_sanctum(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Saint Celestine":
        await saint_celestine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Omnissiah's Blessing":
        await omnissiahs_blessing(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Rally the Charge":
        await rally_the_charge(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ethereal Wisdom":
        await ethereal_wisdom(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Clogged with Corpses":
        await clogged_with_corpses(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ferocious Strength":
        await ferocious_strength(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mob Up!":
        await mob_up(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Convincing Cutouts":
        await convincing_cutouts(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Force Reallocation":
        await force_reallocation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Craftworld Gate":
        await craftworld_gate(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Peacekeeper Drone":
        await peacekeeper_drone(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "World Engine Beam":
        await world_engine_beam(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Khymera Den":
        await khymera_den(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Shroud Cruiser":
        await shroud_cruiser(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Brutal Cunning":
        await brutal_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Techmarine Aspirant":
        await techmarine_aspirant(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Clearcut Refuge":
        await clearcut_refuge(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Dark Angels Cruiser":
        await dark_angels_cruiser(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Repent!":
        await repent(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Kauyon Strike":
        await kauyon_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Eldritch Lance":
        await eldritch_lance(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Sudden Reinforcements":
        await sudden_reinforcements(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Unending Barrage":
        await unending_barrage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ravenous Flesh Hounds":
        await ravenous_flesh_hounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Chaplain Mavros":
        await chaplain_mavros(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ancient Keeper of Secrets":
        await ancient_keeper_of_secrets(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Dawn Blade":
        await the_dawn_blade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Kommando Cunning":
        await kommando_cunning(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Soot-Blackened Axe":
        await soot_blackened_axe(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Painboy Surjery":
        await painboy_surjery(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Evangelizing Ships":
        await evangelizing_ships(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Squadron Redeployment":
        await squadron_redeployment(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Starblaze's Outpost":
        await starblazes_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Brood Chamber":
        await brood_chamber(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Wolf Within":
        await the_wolf_within(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Pinning Razorback":
        await pinning_razorback(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mycetic Spores":
        await mycetic_spores(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Rapid Assault":
        await rapid_assault(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Holy Chapel":
        await holy_chapel(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Move Psyker":
        await move_psyker(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Consumed by the Kindred":
        await consumed_by_the_kindred(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "+1 ATK Warrior":
        await plus_1_atk_warrior(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Indescribable Horror":
        await indescribable_horror(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Attuned Gyrinx":
        await attuned_gyrinx(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Emperor's Warrant":
        await the_emperors_warrant(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Archon's Terror":
        await archons_terror(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Big Mek Kagdrak":
        await big_mek_kagdrak(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Big Mek Kagdrak BLOODIED":
        await big_mek_kagdrak_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Drivin' Ambishun'":
        await drivin_ambishun(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "The Emperor's Champion":
        await the_emperors_champion(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Teleportarium":
        await teleportarium(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Corrupted Teleportarium":
        await corrupted_teleportarium(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Despise":
        await despise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Zarathur's Flamers":
        await zarathurs_flamers(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Inevitable Betrayal":
        await inevitable_betrayal(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hunting Grounds":
        await hunting_grounds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Mind War":
        await mind_war(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Deception":
        await deception(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Noble Deed":
        await noble_deed(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Smash 'n Bash":
        await smash_n_bash(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Seer's Exodus":
        await seers_exodus(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lethal Toxin Sacs":
        await lethal_toxin_sacs(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Sudden Adaptation":
        await sudden_adaptation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Cathedral of Saint Camila":
        await cathedral_of_saint_camila(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Webway Passage":
        await webway_passage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lost in the Webway Harlequin":
        await lost_in_the_webway_harlequin(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Lost in the Webway Opponent":
        await lost_in_the_webway_opponent(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hallucinogen Grenade":
        await hallucinogen_grenade(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Eldritch Storm":
        await eldritch_storm(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Seekers of Slaanesh":
        await seekers_of_slaanesh(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Gauntlet of Fire":
        await gauntlet_of_fire(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Ambush Platform":
        await ambush_platform(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Hallow Librarium":
        await hallow_librarium(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Squiggify":
        await squiggify(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Catachan Outpost":
        await catachan_outpost(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)
    elif self.action_object.action_chosen == "Tellyporta Pad":
        await tellyporta_pad(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card)