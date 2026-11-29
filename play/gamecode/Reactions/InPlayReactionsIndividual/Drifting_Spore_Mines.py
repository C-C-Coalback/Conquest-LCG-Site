async def drifting_spore_mines(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if planet_pos == reaction.misc_target_unit[0]:
            if not player_owning_card.get_card_given_pos(planet_pos, unit_pos).get_unique():
                self.queue_special_damage_begins_sound()
                player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 1, rickety_warbuggy=True,
                                                        shadow_field_possible=True)
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " cannot target unique units.")
