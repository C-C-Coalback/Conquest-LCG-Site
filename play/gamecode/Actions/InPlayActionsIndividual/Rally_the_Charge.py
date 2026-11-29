async def rally_the_charge(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_if_faction_given_pos(planet_pos, unit_pos, "Space Marines", own_event=True):
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
                if primary_player.check_for_warlord(planet_pos, True, primary_player.name_player):
                    can_continue = True
                    possible_interrupts = []
                    if player_owning_card.name_player == primary_player.name_player:
                        possible_interrupts = secondary_player.intercept_check()
                    if player_owning_card.name_player == secondary_player.name_player:
                        possible_interrupts = secondary_player.interrupt_cancel_target_check(
                            planet_pos, unit_pos, intercept_possible=True, event=True)
                        if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                            can_continue = False
                            await self.send_update_message("Immune to enemy card abilities.")
                        elif secondary_player.get_immune_to_enemy_events(planet_pos, unit_pos):
                            can_continue = False
                            await self.send_update_message("Immune to enemy events.")
                    if possible_interrupts and can_continue:
                        can_continue = False
                        await self.send_update_message("Some sort of interrupt may be used.")
                        self.choices_available = possible_interrupts
                        self.choices_available.insert(0, "No Interrupt")
                        self.name_player_making_choices = secondary_player.name_player
                        self.choice_context = "Interrupt Effect?"
                        self.nullified_card_name = self.action_object.action_chosen
                        self.cost_card_nullified = 0
                        self.nullify_string = "/".join(game_update_string)
                        self.first_player_nullified = primary_player.name_player
                        self.nullify_context = "Event Action"
                    if can_continue:
                        command = 2 * primary_player.get_command_given_pos(planet_pos, unit_pos)
                        primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos,
                                                                      command, expiration="EOP")
                        name_card = primary_player.get_name_given_pos(planet_pos, unit_pos)
                        primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                        primary_player.aiming_reticle_coords_hand = None
                        await self.send_update_message(
                            name_card + " gained +" + str(command) + " ATK from Rally the Charge!"
                        )
                        primary_player.resolve_played_any_event()
                        self.action_cleanup()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      "No warlord detected at that planet.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Space Marines unit.")
