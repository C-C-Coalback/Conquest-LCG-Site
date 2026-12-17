async def sicariuss_chosen(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        origin_planet = og_pla
        target_planet = int(game_update_string[2])
        target_pos = int(game_update_string[3])
        if int(game_update_string[1]) == int(secondary_player.get_number()):
            if abs(origin_planet - target_planet) == 1:
                if secondary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                    can_continue = True
                    possible_interrupts = []
                    if player_owning_card.name_player == primary_player.name_player:
                        possible_interrupts = secondary_player.intercept_check()
                    if player_owning_card.name_player == secondary_player.name_player:
                        possible_interrupts = secondary_player.interrupt_cancel_target_check(
                            planet_pos, unit_pos, intercept_possible=True)
                        if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                            can_continue = False
                            await self.send_update_message("Immune to enemy card abilities.")
                    if possible_interrupts and can_continue:
                        can_continue = False
                        await self.send_update_message("Some sort of interrupt may be used.")
                        self.choices_available = possible_interrupts
                        self.choices_available.insert(0, "No Interrupt")
                        self.name_player_making_choices = secondary_player.name_player
                        self.choice_context = "Interrupt Effect?"
                        self.nullified_card_name = current_reaction
                        self.cost_card_nullified = 0
                        self.nullify_string = "/".join(game_update_string)
                        self.first_player_nullified = primary_player.name_player
                        self.nullify_context = "Reaction"
                    if can_continue:
                        secondary_player.move_unit_to_planet(target_planet,
                                                             int(game_update_string[3]),
                                                             origin_planet)
                        new_unit_pos = secondary_player.count_units_at_planet(origin_planet) - 1
                        secondary_player.assign_damage_to_pos(
                            origin_planet, new_unit_pos, 1, context="Sicarius's Chosen", rickety_warbuggy=True)
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.queue_special_damage_begins_sound()
                        self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target units at adjacent planets.")

