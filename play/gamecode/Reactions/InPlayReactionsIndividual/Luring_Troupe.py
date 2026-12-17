async def luring_troupe(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if planet_pos == og_pla:
                if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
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
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        reaction.chosen_first_card = True
                        player_owning_card.get_card_given_pos(planet_pos, unit_pos).move_to_planet_end_of_phase_planet = planet_pos
                        next_phase = ""
                        reaction.misc_target_player = player_owning_card.name_player
                        if self.phase == "DEPLOY":
                            next_phase = "COMMAND"
                        if self.phase == "COMMAND":
                            next_phase = "COMBAT"
                        if self.phase == "COMBAT":
                            next_phase = "HEADQUARTERS"
                        if self.phase == "HEADQUARTERS":
                            next_phase = "DEPLOY"
                        player_owning_card.get_card_given_pos(planet_pos, unit_pos).move_to_planet_end_of_phase_phase = next_phase
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target army units.")
