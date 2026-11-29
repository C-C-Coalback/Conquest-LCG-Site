async def willing_submission(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card or not reaction.chosen_second_card:
            if primary_player.get_number() == game_update_string[1]:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Warlord" or primary_player.get_card_given_pos(planet_pos, unit_pos).aiming_reticle_color != "blue":
                    primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                    if not reaction.chosen_first_card:
                        reaction.chosen_first_card = True
                        reaction.chosen_second_card = False
                    else:
                        reaction.chosen_second_card = True
                        self.reactions_needing_resolving[0].set_player_resolving_reaction(secondary_player.name_player)
                        primary_player.draw_card()
                        await self.send_update_message(secondary_player.name_player +
                                                       " may now choose a unit to damage.")
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " cannot target that unit.")
        else:
            if secondary_player.get_number() == game_update_string[1]:
                if secondary_player.get_card_given_pos(planet_pos, unit_pos).aiming_reticle_color == "blue":
                    secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 1, by_enemy_unit=False)
                    secondary_player.reset_all_aiming_reticles_play_hq()
                    self.delete_reaction()
