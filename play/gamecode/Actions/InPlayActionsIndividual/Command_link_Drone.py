async def command_link_drone(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_card_given_pos(planet_pos, unit_pos).get_is_unit():
            planet, position, attachment_position = self.position_of_selected_attachment
            og_player = self.action_object.misc_target_player
            if og_player == primary_player.name_player:
                if primary_player.move_attachment_card(planet, position, attachment_position, planet_pos, unit_pos):
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    self.position_of_selected_attachment = (-1, -1, -1)
                    self.action_object.position_of_actioned_card = (-1, -1)
                    self.action_cleanup()
            else:
                card = secondary_player.get_attachment_at_pos(planet, position, attachment_position)
                if primary_player.attach_card(card, planet_pos, unit_pos):
                    secondary_player.remove_attachment_from_pos(planet, position, attachment_position)
                    secondary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                  self.action_object.position_of_actioned_card[1])
                    self.position_of_selected_attachment = (-1, -1, -1)
                    self.action_object.position_of_actioned_card = (-1, -1)
                    self.action_cleanup()
    else:
        if secondary_player.get_card_given_pos(planet_pos, unit_pos).get_is_unit():
            planet, position, attachment_position = self.position_of_selected_attachment
            og_player = self.action_object.misc_target_player
            if og_player == secondary_player.name_player:
                card = secondary_player.get_attachment_at_pos(planet, position, attachment_position)
                if secondary_player.attach_card(card, planet_pos, unit_pos, not_own_attachment=True):
                    secondary_player.remove_attachment_from_pos(planet, position, attachment_position)
                    secondary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                  self.action_object.position_of_actioned_card[1])
                    self.position_of_selected_attachment = (-1, -1, -1)
                    self.action_object.position_of_actioned_card = (-1, -1)
                    self.action_cleanup()
            else:
                card = primary_player.get_attachment_at_pos(planet, position, attachment_position)
                if secondary_player.attach_card(card, planet_pos, unit_pos, not_own_attachment=True):
                    primary_player.remove_attachment_from_pos(planet, position, attachment_position)
                    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                                self.action_object.position_of_actioned_card[1])
                    self.position_of_selected_attachment = (-1, -1, -1)
                    self.action_object.position_of_actioned_card = (-1, -1)
                    self.action_cleanup()
