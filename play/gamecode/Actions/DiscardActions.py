from .DiscardActionsIndividual import *


async def update_game_event_action_discard(self, name, game_update_string):
    chosen_discard = int(game_update_string[1])
    pos_discard = int(game_update_string[2])
    if self.action_object.player_with_action == self.name_1:
        primary_player = self.p1
        secondary_player = self.p2
    else:
        primary_player = self.p2
        secondary_player = self.p1
    if not self.action_object.action_chosen:
        if chosen_discard == int(primary_player.number):
            ability = primary_player.discard[pos_discard]
            if ability == "Decaying Warrior Squad":
                if self.phase == "COMBAT":
                    primary_player.aiming_reticle_coords_discard = pos_discard
                    print("found a decaying warrior squad.")
                    self.action_object.action_chosen = ability
            elif ability == "Lethal Toxin Sacs":
                if self.phase == "DEPLOY":
                    if primary_player.resources > 1:
                        primary_player.aiming_reticle_coords_discard = pos_discard
                        self.action_object.action_chosen = ability
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "Hate":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    await self.send_update_message(
                        name + " is playing a " + ability + " from the discard; card removed."
                    )
                    self.action_object.action_chosen = ability
                    self.position_discard_of_card = pos_discard
                    primary_player.harbinger_of_eternity_active = True
                    del primary_player.discard[pos_discard]
                    primary_player.remove_card_from_game(ability)
            elif ability == "Awake the Sleepers":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.spend_resources(1):
                        await self.send_update_message(
                            name + " is playing a " + ability + " from the discard; card removed."
                        )
                        primary_player.discard.remove("Awake the Sleepers")
                        self.action_object.action_chosen = ability
                        primary_player.remove_card_from_game(ability)
                        primary_player.harbinger_of_eternity_active = True
                        await self.send_update_message(
                            "Press the pass button to stop shuffling any more cards in."
                        )
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "Eldritch Reaping":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    await self.send_update_message(
                        name + " is playing a " + ability + " from the discard; card removed."
                    )
                    del primary_player.discard[pos_discard]
                    self.choices_available = ["0", "1", "2", "3", "4", "5"]
                    self.choice_context = "Eldritch Reaping: Enemy Announce"
                    self.name_player_making_choices = secondary_player.name_player
                    self.misc_target_choice = ""
                    self.action_object.action_chosen = ability
            elif ability == "Drudgery":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.can_play_limited:
                        if primary_player.spend_resources(2):
                            await self.send_update_message(
                                name + " is playing a " + ability + " from the discard; card removed."
                            )
                            primary_player.can_play_limited = False
                            del primary_player.discard[pos_discard]
                            self.action_object.action_chosen = ability
                            primary_player.harbinger_of_eternity_active = True
                            primary_player.remove_card_from_game(ability)
                            self.action_object.chosen_first_card = False
                        else:
                            await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                              "Insufficient resources.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Already played a Limited card.")
            elif ability == "Vivisection":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.spend_resources(3):
                        await self.send_update_message(
                            name + " is playing a " + ability + " from the discard; card removed."
                        )
                        del primary_player.discard[pos_discard]
                        self.action_object.action_chosen = ability
                        primary_player.harbinger_of_eternity_active = True
                        primary_player.remove_card_from_game(ability)
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "Recycle":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.spend_resources(1):
                        await self.send_update_message(
                            name + " is playing a " + ability + " from the discard; card removed."
                        )
                        self.action_object.action_chosen = ability
                        primary_player.harbinger_of_eternity_active = True
                        primary_player.remove_card_from_game(ability)
                        del primary_player.discard[pos_discard]
                        self.action_object.misc_counter = 0
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "Extermination":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.spend_resources(5):
                        await self.send_update_message(
                            name + " is playing a " + ability + " from the discard; card removed."
                        )
                        self.action_object.action_chosen = ability
                        primary_player.harbinger_of_eternity_active = True
                        primary_player.remove_card_from_game(ability)
                        del primary_player.discard[pos_discard]
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "Mechanical Enhancement":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.spend_resources(2):
                        await self.send_update_message(
                            name + " is playing a " + ability + " from the discard; card removed."
                        )
                        self.action_object.action_chosen = ability
                        primary_player.harbinger_of_eternity_active = True
                        del primary_player.discard[pos_discard]
                        primary_player.remove_card_from_game(ability)
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "The Strength of the Enemy":
                if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                    if primary_player.spend_resources(2):
                        del primary_player.discard[pos_discard]
                        self.action_object.action_chosen = ability
                        self.action_object.chosen_first_card = False
                        await self.send_update_message("Please choose an enemy unit first.")
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                          "Insufficient resources.")
            elif ability == "Reanimation Protocol":
                if not primary_player.used_reanimation_protocol:
                    if primary_player.search_for_card_everywhere("Harbinger of Eternity"):
                        await self.send_update_message(
                            name + " is playing a " + ability + " from the discard; card removed."
                        )
                        self.action_object.action_chosen = ability
                        primary_player.harbinger_of_eternity_active = True
                        del primary_player.discard[pos_discard]
                        primary_player.used_reanimation_protocol = True
                        primary_player.remove_card_from_game(ability)
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Cannot use ability",
                                                      "Already played a Reanimation Protocol.")
    elif self.action_object.action_chosen == "Drudgery":
        await drudgery(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Eternity Gate":
        await eternity_gate(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Awake the Sleepers":
        await awake_the_sleepers(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Soul Seizure":
        await soul_seizure(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Merciless Reclamation":
        await merciless_reclamation(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Triumvirate of Ynnead":
        await triumvirate_of_ynnead(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Spore Burst":
        await spore_burst(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Evolutionary Adaptation":
        await evolutionary_adaptation(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Imotekh the Stormlord":
        await imotekh_the_stormlord(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Repair Bay":
        await repair_bay(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)
    elif self.action_object.action_chosen == "Particle Whip":
        await particle_whip(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard)