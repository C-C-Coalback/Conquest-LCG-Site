async def third_eye_of_trazyn(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if game_update_string[1] == primary_player.number:
                if reaction.misc_target_planet == planet_pos:
                    if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        reaction.chosen_first_card = True
                    else:
                        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                          current_reaction + " can only target army units.")
