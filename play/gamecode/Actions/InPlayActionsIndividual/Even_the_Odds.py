async def even_the_odds(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if self.action_object.misc_player_storage == game_update_string[1]:
            origin_planet, origin_pos, origin_attach_pos = self.action_object.misc_target_attachment
            dest_planet = int(game_update_string[2])
            dest_pos = int(game_update_string[3])
            can_continue = True
            if player_owning_card.name_player == secondary_player.name_player:
                if secondary_player.get_immune_to_enemy_events(dest_planet, dest_pos):
                    can_continue = False
                    await self.send_update_message("Immune to enemy events.")
            if can_continue:
                if player_owning_card.move_attachment_card(origin_planet, origin_pos, origin_attach_pos,
                                                           dest_planet, dest_pos):
                    player_owning_card.reset_aiming_reticle_in_play(origin_planet, origin_pos)
                    self.action_object.chosen_second_card = True
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
                    self.action_object.chosen_second_card = True
                    self.action_object.misc_target_attachment = (-1, -1, -1)
                    self.action_object.misc_player_storage = ""
                    primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                    primary_player.aiming_reticle_coords_hand = None
                else:
                    await self.send_update_message("Invalid attachment movement.")
